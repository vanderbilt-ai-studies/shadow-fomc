"""Checks for #10: the page is data-driven and the generator reads results/ correctly.

Run: python3 -m unittest discover -s tests -v
"""

import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_artifact_data as bad  # noqa: E402
import snapshot as snap  # noqa: E402

PAGE = snap.REPO_ROOT / "artifact" / "index.html"


class ArtifactDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = bad.build(snap.REPO_ROOT / "results")

    def test_page_has_no_meeting_data_and_loads_data_js(self):
        html = PAGE.read_text()
        self.assertIn('<script src="data.js"></script>', html)
        self.assertEqual(re.findall(r"20\d\d-\d\d-\d\d", html), [], "page must not hardcode meeting dates")
        self.assertIn("Simulation — not statements by Federal Reserve officials.", html)

    def test_backtests_and_pending_headline(self):
        names = [b["snapshot"] for b in self.data["backtests"]]
        for n in names:
            self.assertEqual(snap.load_meetings()[n]["meeting_end"], n)
        self.assertGreaterEqual(len(names), 1)
        self.assertTrue(all(b["role"] == "backtest" for b in self.data["backtests"]))
        if not self.data["headline"]["runs_by_variant"]:
            self.assertTrue(self.data["headline"]["variant_info"], "pending headline needs its variants' cutoffs")

    def test_every_citation_resolves_to_a_source_url(self):
        for b in self.data["backtests"]:
            self.assertEqual(b["unresolved_citations"], [], b["snapshot"])
            self.assertTrue(all(c["url"] for c in b["citations"].values()), b["snapshot"])

    def test_redline_keeps_paragraphs(self):
        d = bad.word_diff("A b.\n\nC d.", "A x.\n\nC d.")
        self.assertIn(["=", bad.PARA + " C d."], d)
        self.assertIn(["-", "b."], d)
        self.assertIn(["+", "x."], d)

    def test_summary_renders_from_data_only(self):
        """Every figure, name and verdict in the executive summary comes from data.js; none is written into the page."""
        S = self.data["summary"]
        page = PAGE.read_text()
        self.assertIn("overviewHtml()", page)
        html = page.split('<script src="data.js"></script>', 1)[1]  # the page's own code
        self.assertIn("D.summary", html)
        self.assertNotIn("of 24", page)
        values = set()
        for c in S["cards"]:
            values.update(x for x in (c.get("model"), c.get("baseline"), c.get("verdict")) if x and x != "Pending")
        values.update(v for v in re.findall(r"\d+\.\d{2,}|\d{2,}\.\d+", json.dumps(S))
                      if (float(v) * 8) % 1)  # distinctive decimal figures (exact eighths are the page's fraction table)
        values.update(re.findall(r"\d+ of \d+", json.dumps(S["cards"])))           # every "k of n"
        for b in self.data["backtests"]:
            values.update(m["name"].split()[-1] for m in b["runs"][0]["members"])  # member surnames
        values.add(S["key_finding"])
        leaked = sorted(v for v in values if v in html)
        self.assertEqual(leaked, [], "summary content hardcoded in the page")

    def test_summary_repo_facts_are_read_from_the_repo(self):
        R = self.data["summary"]["repo"]
        skills = list((snap.REPO_ROOT / ".claude" / "skills").glob("*/SKILL.md"))
        self.assertEqual(R["skills_total"], len(skills))
        self.assertEqual(R["member_skills"], len([s for s in skills if s.parent.name.startswith("member-")]))
        self.assertEqual(R["decisions"], len(re.findall(r"^\| D\d+ \|", (snap.REPO_ROOT / "SPEC.md").read_text(), re.M)))
        self.assertIsInstance(R["tests"], int)

    def test_summary_cards_headline_first_and_honest(self):
        cards = self.data["summary"]["cards"]
        self.assertEqual(cards[0]["key"], "december")
        if not self.data["headline"]["runs_by_variant"]:
            self.assertEqual(cards[0]["status"], "pending")
        votes = next((c for c in cards if c["key"] == "votes"), None)
        if votes and "stored round: model" in votes["baseline"]:
            m, b = map(int, re.search(r"model (\d+) vs majority (\d+)", votes["baseline"]).groups())
            self.assertEqual("beats the model" in votes["verdict"], b > m)

    def test_december_card_fills_from_headline_runs(self):
        fake = {"meeting_end": "2026-12-09", "runs_by_variant": {"final": {
            "pooled": {"decision": "hold", "pooled_split": "20 hold vs 16 raise_25", "score": {"available": False}}, "mock": True}}}
        card = bad.summary_cards([], fake)[0]
        self.assertEqual((card["status"], card["tone"]), ("ready", "pending"))
        self.assertIn("hold", card["model"])

    # ---- D39: every summary example that names a member says Simulated or Actual

    def surnames(self):
        return sorted({m["name"].split()[-1] for b in self.data["backtests"] for m in b["runs"][0]["members"]})

    @staticmethod
    def label_problems(summary: dict, surnames: list) -> list:
        segs = [(f"step {st['name']}", g) for st in summary.get("steps", []) for g in st["segments"]]
        segs += [("key finding", g) for g in summary.get("key_finding_segments", [])]
        problems = []
        for where, g in segs:
            text = g["text"] + " " + " ".join(e["from"] + " " + e["to"] for e in g.get("edits") or [])
            named = [n for n in surnames if re.search(rf"\b{n}\b", text)]
            if named and g["label"] not in ("Simulated", "Actual"):
                problems.append(f"{where}: names {named} without a Simulated/Actual label ({g['label']})")
            if g["label"] == "Simulated":
                bare = [n for n in surnames if re.search(rf"(?<!simulated ){n}\b", g["text"])]
                if bare:
                    problems.append(f"{where}: simulated agent(s) {bare} not called 'the simulated [Name]'")
        for c in summary.get("cards", []):
            for field in ("model", "baseline", "verdict"):
                named = [n for n in surnames if re.search(rf"\b{n}\b", c.get(field) or "")]
                if named:
                    problems.append(f"card {c['key']}.{field}: names {named} without a label")
        return problems

    def test_summary_examples_label_simulated_and_actual(self):
        S = self.data["summary"]
        self.assertEqual(self.label_problems(S, self.surnames()), [])
        if S.get("steps"):
            vote = next(st for st in S["steps"] if st["name"] == "Vote")
            labels = [g["label"] for g in vote["segments"]]
            self.assertEqual(labels[0], "Simulated")
            if any(b["scores"].get(b["runs"][0]["run"]) for b in self.data["backtests"]):
                self.assertIn("Actual", labels)  # actual shown next to simulated where it exists

    def test_label_check_catches_unlabeled_and_bare_names(self):
        if not self.data["summary"].get("steps"):
            self.skipTest("no featured meeting")
        names = self.surnames()
        bad1 = json.loads(json.dumps(self.data["summary"]))
        bad1["steps"][3]["segments"][0]["label"] = "Example"
        self.assertTrue(any("without a Simulated/Actual label" in p for p in self.label_problems(bad1, names)))
        bad2 = json.loads(json.dumps(self.data["summary"]))
        bad2["steps"][3]["segments"][0]["text"] = bad2["steps"][3]["segments"][0]["text"].replace("the simulated ", "")
        self.assertTrue(any("not called 'the simulated" in p for p in self.label_problems(bad2, names)))

    def test_page_script_parses(self):
        """A quoting slip in the page script blanks the whole page; node --check catches it (skipped without node)."""
        import shutil
        import subprocess
        import tempfile
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = PAGE.read_text().split('<script src="data.js"></script>', 1)[1].split("<script>", 1)[1].split("</script>", 1)[0]
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(js)
        r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
        Path(f.name).unlink()
        self.assertEqual(r.returncode, 0, r.stderr)

    # ---- D40: the explainer

    def test_explainer_is_data_only(self):
        """No explainer figure, title, verdict or caption is written into the page code."""
        E = self.data["explainer"]
        page = PAGE.read_text()
        code = page.split('<script src="data.js"></script>', 1)[1]
        values = set()
        for m in E["meetings"]:
            values.update(c["title"] for c in m["cards"])
            values.update(g["text"] for seg in m["segments"].values() for g in seg)
            values.update(r["verdict"] for r in m["score_rows"] if r.get("verdict"))
            values.update(s["surname"] for s in m["seats"])
            values.add(m["snapshot"])
        values.update(v for v in re.findall(r"\d+\.\d{2,}|\d{2,}\.\d+", json.dumps(E)) if (float(v) * 8) % 1)
        self.assertEqual(sorted(v for v in values if v and v in code), [])
        self.assertIn("D.explainer", code)

    def test_explainer_labels_simulated_and_actual(self):
        E = self.data["explainer"]
        names = self.surnames()
        fake = {"steps": [{"name": f"explainer {m['id']} {k}", "segments": seg} for m in E["meetings"] for k, seg in m["segments"].items()]}
        self.assertEqual(self.label_problems(fake, names), [])
        for m in E["meetings"]:
            if m["actual_vote"]:
                self.assertIn("Actual", [g["label"] for g in m["segments"]["vote"]], m["id"])
                self.assertTrue(all(s["actual_vote"] in ("yes", "dissent") for s in m["seats"]))
            else:
                self.assertTrue(all(s["actual_vote"] is None for s in m["seats"]))
        html = PAGE.read_text()
        for s in ("'s view (AI-written)", "Simulated vote", "Simulated committee", "Simulated edits", "Actual edits (Fed)", "Show actual vote",
                  "model output", "what really happened"):
            self.assertIn(s, html)

    def test_explainer_controls_motion_and_no_network(self):
        html = PAGE.read_text()
        code = html.split('<script src="data.js"></script>', 1)[1]
        for s in ('"ArrowRight"', '"ArrowLeft"', "prefers-reduced-motion: reduce", "aria-live", "Skip to overview", "w-start", "w-prev", "w-next"):
            self.assertIn(s, html)
        self.assertEqual(re.findall(r"\bfetch\(|XMLHttpRequest|WebSocket|import\(", code), [])
        self.assertEqual(re.findall(r'<script src="(?!data\.js)', html), [])  # no external libraries

    def test_explainer_meetings_and_headline_appear_automatically(self):
        E = self.data["explainer"]
        heads = sorted(r["snapshot"] for r in (self.data["headline"].get("runs_by_variant") or {}).values())
        self.assertEqual([m["id"] for m in E["meetings"]], sorted(b["snapshot"] for b in self.data["backtests"]) + heads)
        self.assertEqual([s["key"] for s in E["steps"]], ["inputs", "committee", "tally", "vote", "statement", "score"])
        rec = dict(self.data["backtests"][0])
        fake = bad.explainer(self.data["backtests"], {"runs_by_variant": {"final": dict(rec, variant="final")}})
        self.assertEqual(fake["meetings"][-1]["kind"], "headline")
        self.assertEqual(fake["default"], rec["snapshot"])          # a headline with an actual result opens first

    def test_unscored_headline_is_not_the_default(self):
        """D41: before the headline has an actual result, the page opens on the meeting with real dissents."""
        E = self.data["explainer"]
        pending = [m["id"] for m in E["meetings"] if m["kind"] == "headline" and not m.get("actual_vote")]
        if not pending:
            self.skipTest("no unscored headline run in results/")
        self.assertNotIn(E["default"], pending)

    def test_member_rows_on_page_are_labeled(self):
        html = PAGE.read_text()
        for s in ("simulated: prefers", "'>simulated: \" + ", "actual: \" + ", "Simulated go-round of the simulated", "the simulated \" + "):
            self.assertIn(s, html)

    # ---- D41: one linear walkthrough

    def test_walkthrough_has_eight_steps_and_no_separate_views(self):
        html = PAGE.read_text()
        self.assertIn('const ORDER = ["intro", "question", "inputs", "committee", "tally", "vote", "statement", "score", "overview"];', html)
        for gone in ('id="explainer"', "open-explainer", "summaryRender", "x-auto", "Watch how a meeting is simulated"):
            self.assertNotIn(gone, html)
        for keep in ("Explore further", "Start over", "Step ", "Skip to the overview"):
            self.assertIn(keep, html)

    def test_animation_only_on_next(self):
        """Nothing animates unless the reader clicks Next (or Start / the right arrow, which act as Next)."""
        code = PAGE.read_text().split('<script src="data.js"></script>', 1)[1]
        self.assertIn("if (RM || !xs.animate) { fn(); return; }", code)
        self.assertEqual(sorted(set(re.findall(r"go\([^)]*, (true|false)\)", code))), ["false", "true"])
        animated = re.findall(r"go\(([^,]+), true\)", code)
        self.assertTrue(all(a.strip() in ("1", "xs.step + 1", "+b.dataset.go") for a in animated), animated)

    def test_every_step_has_a_data_headline_and_page_caption(self):
        E = self.data["explainer"]
        html = PAGE.read_text()
        for m in E["meetings"]:
            for k in ("question", "inputs", "committee", "tally", "vote", "statement", "score"):
                self.assertTrue(m["headlines"].get(k), (m["id"], k))
                self.assertNotIn(m["headlines"][k], html)       # generated from data, not written into the page
                self.assertIn(f"    {k}: \"What you're looking at:", html)

    def test_glossary_defines_required_terms(self):
        html = PAGE.read_text()
        for term in ("FOMC", "basis point", "dissent", "dot plot", "hawkish", "dovish", "baseline", "Brier score"):
            self.assertRegex(html, r'\w+: \["' + re.escape(term) + '", "', term)

    def test_default_meeting_has_real_dissents(self):
        E = self.data["explainer"]
        dflt = next(m for m in E["meetings"] if m["id"] == E["default"])
        if dflt["kind"] == "headline" and dflt.get("actual_vote"):
            return                                                    # after the decision the headline opens first
        if any(m.get("actual_vote") and m["actual_vote"]["dissenters"] for m in E["meetings"]):
            self.assertTrue(dflt["actual_vote"]["dissenters"])

    def test_question_step_is_labeled_real_data(self):
        for m in self.data["explainer"]["meetings"]:
            labels = {g["label"] for g in m["segments"]["question"]}
            self.assertTrue(labels <= {"Actual", "Market data"}, labels)

    # ---- D42: a dot plot chart at every meeting

    def test_every_meeting_has_a_dot_plot(self):
        for m in self.data["explainer"]["meetings"]:
            P = m["dot_plot"]
            year = int(m["meeting_end"][:4])
            self.assertEqual(P["horizons"], [str(year), str(year + 1), str(year + 2), "Longer run"], m["id"])
            self.assertTrue(P["official"] and P["official"]["dots"], m["id"])     # something real to plot
            if P["simulated"]:
                self.assertEqual(P["sim_label"], f"Simulated ({len(P['simulated']['members'])} voters)")
            if P["official_kind"] == "actual":
                self.assertEqual(P["official"]["meeting"], m["meeting_end"])
                self.assertEqual(P["official_label"], f"Actual ({P['official']['n']} participants)")
            else:
                self.assertFalse(P["scored"], m["id"])
                self.assertLess(P["official"]["meeting"], m["meeting_end"])
                self.assertTrue(P["caption"].startswith("Not scored"), P["caption"])
            self.assertEqual(P["scored"], any(r["key"] == "dots" for r in m["score_rows"]), m["id"])

    def test_dot_plot_labels_for_sep_and_non_sep_meetings(self):
        by = {m["id"]: m["dot_plot"] for m in self.data["explainer"]["meetings"]}
        if "2026-09-16" in by:
            P = by["2026-09-16"]
            self.assertEqual((P["sim_label"], P["official_label"], P["scored"]), ("Simulated (12 voters)", "Actual (18 participants)", True))
            self.assertEqual(P["official"]["dots"]["2026"], [[4.375, 4], [4.125, 12], [3.875, 2]])
            self.assertEqual(P["official"]["median"]["2026"], 4.1)
            self.assertEqual(P["simulated"]["median"]["2026"], 3.875)            # same numbers the scorer uses (no change)
        if "2026-10-28" in by:
            P = by["2026-10-28"]
            self.assertEqual(P["official_label"], "Most recent official dot plot (Sep 16, 2026); the Fed doesn't publish one at this meeting.")
            self.assertEqual(P["official"]["meeting"], "2026-09-16")
            self.assertFalse(P["scored"])

    def test_actual_dots_are_anonymous(self):
        """Only simulated dots carry a member name; the Fed's dots are value/count pairs and never labeled."""
        for m in self.data["explainer"]["meetings"]:
            O = m["dot_plot"]["official"]
            for h, rows in O["dots"].items():
                self.assertTrue(all(len(r) == 2 and all(isinstance(x, (int, float)) for x in r) for r in rows), (m["id"], h))
        code = PAGE.read_text().split('<script src="data.js"></script>', 1)[1]
        chart = code.split("function dotChart(m) {", 1)[1].split("function wireDots", 1)[0]
        self.assertEqual(chart.count("data-m="), 1)                      # one place adds names: the simulated dots
        self.assertIn("S.members.forEach", chart.split("data-m=")[0])
        self.assertIn("anonymous", chart)

    def test_dot_chart_used_in_scoring_and_overview(self):
        code = PAGE.read_text().split('<script src="data.js"></script>', 1)[1]
        score = code.split("    score(m) {", 1)[1].split("\n    },", 1)[0]
        self.assertIn("dotChart(m)", score)
        self.assertIn("wireDots(", score)
        self.assertIn("sec.innerHTML = dotChart(M)", code)
        for gone in ("dotsHtml", "so there is no [[dotplot|dot plot]] to compare"):
            self.assertNotIn(gone, code)
        for keep in ("tabindex='0' role='button'", '"Enter"', "aria-live='polite'", "[[dotplot|Dot plot]]"):
            self.assertIn(keep, code)
        self.assertRegex(code, r'dotplot: \["dot plot", "[^"]*four times a year[^"]*"\]')

    def test_data_and_ai_notice_on_the_opening_step(self):
        """D45 (#20): the opening step shows the data and AI notice; its text lives in data, not the page."""
        n = self.data["notice"]
        for phrase in ("written by AI", "never said by any Federal Reserve official", "public", "Anthropic",
                       "stores nothing about you", "Google", "not investment advice"):
            self.assertIn(phrase, n["text"])
        page = PAGE.read_text()
        intro = page[page.index("function introHtml()"):page.index("const meetingButtons")]
        self.assertIn("D.notice.text", intro)
        self.assertNotIn("not investment advice", page)

    # ---- D46 (#22): the whole project on the page

    def test_project_sections_present_and_rendered_from_data(self):
        P = self.data["project"]
        self.assertEqual([r["id"] for r in P["judged"]["rows"]], [f"E{i}" for i in range(1, 10)])
        self.assertTrue(all(r["state"] in ("met", "ontrack", "pending", "notmet") for r in P["judged"]["rows"]))
        self.assertGreaterEqual(len(P["decisions"]), 5)
        self.assertTrue(P["honest"] and P["credits"] and P["december"]["timeline"])
        page = PAGE.read_text()
        code = page.split('<script src="data.js"></script>', 1)[1]
        for fn in ("projectDecHtml()", "projectJudgedHtml()", "projectList(D.project.honest)",
                   "projectList(D.project.decisions)", "projectList(D.project.credits)"):
            self.assertIn(fn, code)
        leaked = [x for x in [P["december"]["prediction"], P["december"]["basis"], P["judged"]["intro"]]
                  + [r["status"] for r in P["judged"]["rows"]] + [d["text"] for d in P["decisions"]] if x and x in code]
        self.assertEqual(leaked, [], "project text hardcoded in the page")

    def test_project_statuses_follow_the_repo(self):
        rows = {r["id"]: r for r in self.data["project"]["judged"]["rows"]}
        trial = (snap.REPO_ROOT / "tests" / "peer-trial.md").read_text()
        real = trial.split("## Practice run")[0]                       # the simulated practice reader doesn't count
        cells = [c.strip() for c in re.findall(r"^\| Pass [^|]*\|([^|]*)\|", real, re.M)]
        self.assertEqual(rows["E9"]["state"] == "met", any(c.lower().startswith("yes") for c in cells))   # a "No" is not met
        self.assertEqual(rows["E9"]["state"] == "pending", not any(cells))
        honest = " ".join(h["text"] for h in self.data["project"]["honest"])
        self.assertIn("unchanged since" if not bad.scorer_lock.problems() else "has changed", honest)
        early = self.data["headline"]["runs_by_variant"].get("early")
        if early:
            sha = json.loads((snap.SNAPSHOTS_DIR / early["snapshot"] / snap.FROZEN).read_text())["sha256"]
            matches = all(r["snapshot_hash"] == sha for r in early["runs"])
            self.assertEqual(rows["E1"]["status"].startswith("Early: met."), matches)
            for r in early["runs"]:
                t = r["tokens"] if isinstance(r["tokens"], int) else r["tokens"]["total"]
                self.assertIn(f"{t:,}", rows["E7"]["status"])  # exact counts (was rounded to 10k before Dec 8)
            if not self.data["headline"]["runs_by_variant"].get("final"):
                self.assertNotEqual(rows["E1"]["state"], "met")  # the final snapshot isn't run yet

    def test_e8_follows_the_owners_marks(self):
        rows = {r["id"]: r for r in self.data["project"]["judged"]["rows"]}
        final = self.data["headline"]["runs_by_variant"].get("final")
        if not final:
            return
        marks = bad.owner_marks(snap.REPO_ROOT / "tests" / "reasoning-grader-calibration.md", final["snapshot"])
        if not all(len(marks.get(r["run"], [])) >= 3 for r in final["runs"]):
            return
        all_yes = all(m.startswith("yes") for r in final["runs"] for _, m in marks[r["run"]])
        self.assertEqual(rows["E8"]["state"], "met" if all_yes else "notmet")
        self.assertNotIn("pending", rows["E8"]["status"])

    def test_early_run_shows_only_the_market_odds_it_could_see(self):
        for m in self.data["explainer"]["meetings"]:
            if m.get("variant") == "early":
                mk = bad.mp.for_snapshot(m["snapshot"])
                self.assertIn(f"{mk['probabilities'][mk['most_likely']]:g}%", m["headlines"]["question"])

    def test_a_tie_with_a_baseline_reads_as_parity_d51(self):
        self.assertIn("parity", bad.tie_reading(10, 10))
        self.assertIn("parity", bad.tie_reading(0.35, 0.35, higher_is_better=False))
        self.assertEqual(bad.tie_reading(11, 10), "better than the baseline")
        self.assertEqual(bad.tie_reading(0.30, 0.35, higher_is_better=False), "better than the baseline")

    def test_page_says_how_to_run_it_for_future_meetings(self):
        use = " ".join(u["text"] for u in self.data["project"]["use"])
        self.assertIn("github.com/vanderbilt-ai-studies/shadow-fomc", use)
        self.assertIn("next_meeting.py", use)
        self.assertIn("NEW-MEMBER", use)
        self.assertIn("D.project.use", PAGE.read_text())

    # ---- D47 (#23): whole project at a high level, readable

    def test_every_meeting_says_what_it_is(self):
        for m in self.data["explainer"]["meetings"]:
            self.assertTrue(m["label"] and m["role_line"])
            if m["kind"] == "backtest":
                self.assertIn("re-run", m["label"])
                self.assertIn("not a clean test", m["role_line"])
            elif m["variant"] == "early":
                self.assertIn("isn't graded", m["role_line"])
        page = PAGE.read_text()
        self.assertIn("m.role_line", page)
        self.assertNotIn("before it happens with", page)  # the past meetings were re-run, not predicted

    def test_unscored_meeting_shows_what_will_be_compared(self):
        for m in self.data["explainer"]["meetings"]:
            if m.get("actual_vote"):
                self.assertEqual(m["pending_scorecard"], [])
                continue
            labels = [r["label"] for r in m["pending_scorecard"]]
            self.assertIn("Rate decision", labels)
            self.assertIn("Vote and dissents", labels)
            self.assertTrue(all(r["simulated"] and r["baselines"] for r in m["pending_scorecard"]))
            if m["dot_plot"]["simulated"]:
                self.assertIn("scored after the decision", m["dot_plot"]["score_note"])

    def test_dots_note_matches_the_meeting(self):
        for m in self.data["explainer"]["meetings"]:
            P = m["dot_plot"]
            expected = "grades" if P["scored"] else ("scored after the decision" if m["question"] and P["official_label"].endswith("published with the decision.") else "comparison only")
            self.assertIn(expected, P["score_note"])

    def test_project_text_has_no_internal_codes(self):
        P = self.data["project"]
        text = " ".join([x["q"] + " " + x["a"] for x in P["answers"]] + [P["limits_short"], P["judged"]["intro"]] + [r["status"] + " " + r["standard"] for r in P["judged"]["rows"]]
                        + [x["text"] for k in ("honest", "decisions", "testing", "credits") for x in P[k]]
                        + [m["role_line"] for m in self.data["explainer"]["meetings"]])
        self.assertEqual(re.findall(r"\bD\d{1,2}\b|\bE\d\b|\b[0-9a-f]{7}\b|raise_25|lower_25", text), [])

    def test_decisions_describe_logan_and_cook_correctly(self):
        t = " ".join(d["text"] for d in self.data["project"]["decisions"])
        self.assertIn("the real Logan called for more rate rises", t)
        self.assertNotIn("simulated Logan signaled", t)

    def test_opening_screen_gives_the_three_answers(self):
        """Practice peer trial (Dec 5): the opening screen answers the three E9 questions, from data."""
        A = self.data["project"]["answers"]
        self.assertEqual([x["q"] for x in A], ["What does it predict for December?", "What did the Fed decide?", "Did it beat the simple guesses?"])
        html = PAGE.read_text()
        self.assertIn("D.project.answers", html)
        for x in A:
            self.assertTrue(x["a"])
            self.assertNotIn(x["a"], html)                               # generated, not written into the page
        P = (self.data["headline"].get("runs_by_variant") or {})
        decided = any(((r.get("pooled") or {}).get("score") or {}).get("available") for r in P.values())
        if any(c["key"] == "rate" and c["tone"] == "tie" for c in self.data["summary"]["cards"]):
            # before the decision the practice meetings say "so was market pricing"; after it, December's own result
            self.assertIn("matched the market" if decided else "so was market pricing", A[2]["a"])
        if P and not decided:
            self.assertTrue(A[1]["a"].startswith("Not announced yet."))
            self.assertTrue(A[2]["a"].startswith("For December, scored after the decision."))

    def test_opening_answers_after_the_decision(self):
        ps = {"actual_decision": "raise_25", "actual_vote": "11-1", "actual_dissenters": ["X"], "decision_right": True,
              "market_baseline": {"right": True}}
        A = bad.opening_answers("2026-12-09", "A 1/4-point rise; vote 12–0, no dissents.", "This is the official prediction, committed before the decision.",
                                ps, "raise_25", ("raise_25", 98.1), "past.", [4.0, 4.25])
        self.assertEqual(A[1]["a"], "A 1/4-point rise, to 4 to 4-1/4 percent (4%–4.25%); vote 11–1, with 1 dissent.")
        self.assertIn("right: it matched the market (both right) and beat “no change” (it was wrong)", A[2]["a"])
        self.assertNotIn("X", A[1]["a"] + A[2]["a"])                       # no member names on the opening screen
        wrong = dict(ps, actual_decision="hold", decision_right=False, actual_dissenters=[], market_baseline={"right": False})
        A = bad.opening_answers("2026-12-09", "p", "", wrong, "raise_25", None, "", None)
        self.assertEqual(A[1]["a"], "A hold; vote 11–1, no dissents.")
        self.assertIn("wrong: it did no better than the market (both wrong) and lost to “no change” (it was right)", A[2]["a"])
        self.assertIn("no the market was recorded", bad.opening_answers("d", "p", "", dict(ps, market_baseline=None), "raise_25", None, "")[2]["a"])

    def test_decided_final_runs_open_first(self):
        b = self.data["backtests"]
        if len(b) < 2:
            self.skipTest("needs two past meetings to stand in for early and final")
        fake = bad.explainer([], {"runs_by_variant": {"early": dict(b[1], variant="early"), "final": dict(b[0], variant="final")}})
        self.assertEqual(fake["default"], b[0]["snapshot"])               # final, though early sorts first and is later

    def test_december_card_uses_plain_words(self):
        card = self.data["summary"]["cards"][0]
        for key in ("raise_25", "raise_50", "lower_25", "lower_50"):
            self.assertNotIn(key, card["model"])
        self.assertNotIn("raise_", self.data["project"]["december"]["prediction"] + self.data["project"]["december"]["basis"])

    def test_dot_plot_text_comes_from_data(self):
        page = PAGE.read_text()
        for m in self.data["explainer"]["meetings"]:
            P = m["dot_plot"]
            for s in (P["sim_label"], P["official_label"], P["caption"]):
                self.assertNotIn(s, page)

    def test_label_stripped_from_member_text(self):
        self.assertEqual(bad.strip_label("Text.\n\n*Simulation — not statements by Federal Reserve officials.*"), "Text.")


if __name__ == "__main__":
    unittest.main()


class PeerTrialTests(unittest.TestCase):
    def test_a_recorded_no_is_not_met(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "peer-trial.md"
            f.write_text("## Record\n\n| Time used | About 15 minutes |\n| Pass (all three right within 5 minutes)? | No: over time |\n\n"
                         "## Practice run (Dec 5)\n\n| Pass (all three right within 5 minutes)? | Yes |\n")
            trials = bad.peer_trial_results(f)
            self.assertEqual(len(trials), 1)                      # the practice run doesn't count
            self.assertFalse(trials[0]["passed"])
            self.assertEqual(bad.e9_row(trials)[0], "notmet")
            self.assertEqual(bad.e9_row([])[0], "pending")
            self.assertEqual(bad.e9_row(trials + [{"passed": True, "pass_cell": "Yes", "time": ""}])[0], "met")


class StepBarTests(unittest.TestCase):
    def test_step_bar_is_sticky_not_fixed(self):
        # #29: a fixed bar covered the footer, the last line of every step; a sticky one takes its own place
        css = re.search(r"\.w-nav \{([^}]*)\}", PAGE.read_text()).group(1)
        self.assertIn("position: sticky", css)
        self.assertNotIn("position: fixed", css)
