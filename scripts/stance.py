"""Sentence selection for digests (D27): stance and conclusion sentences first, conditionals kept whole.

Shared by build_digests.py and checks/digests.py so the coverage check tests the same notion of
"strongest stance sentence" that the builder must include.
"""

from __future__ import annotations

import re
from typing import List

# Forward-looking policy conclusions: what the speaker thinks should happen.
STRONG = [re.compile(p, re.I) for p in [
    r"appropriate to (?:raise|lower|cut|hold|increase|reduce|adjust|tighten|ease|move|keep|maintain|remain)",
    r"\bwork to do\b", r"\binclined to\b", r"would (?:likely )?be (?:needed|necessary|warranted|appropriate)",
    r"will (?:likely )?be (?:needed|necessary|warranted)", r"\b(?:need|needs|needed) to (?:raise|tighten|move|act|be more)",
    r"further (?:tightening|firming|increase|increases|adjustment|upward|rate)", r"(?:tightening|firming) (?:would|will|may|is)",
    r"\b(?:support|supported|favor|favored|prefer|preferred)(?:s)? (?:holding|raising|lowering|cutting|maintaining|a (?:rate )?(?:increase|cut|hike|reduction))",
    r"\b(?:raise|raising|hike|increase|lower|lowering|cut|cutting) (?:the|our) (?:policy rate|federal funds|target range|rate)",
    r"\bnot (?:appropriately |sufficiently |yet |very )?restrictive", r"\bwell positioned\b", r"\bon hold\b",
    r"\bwhen (?:the FOMC|the Committee|we) meets?\b", r"\b(?:next|upcoming|coming) meeting", r"\blate this year\b",
    r"\bI (?:would|will) (?:support|vote|favor|prefer)", r"\bdissent", r"\b(?:should|must) (?:raise|hold|cut|tighten|ease|act)",
    r"policy (?:is|remains|was) (?:restrictive|neutral|accommodative|in a good)", r"\bmore restrictive\b",
    r"\bno (?:need|rush|urgency)\b", r"\bpatient\b", r"\bwait(?:ing)? (?:for|to see)\b", r"\bdeliver price stability\b",
]]
POLICY_TERMS = [r"inflation", r"\bpolicy\b", r"restrictive", r"neutral", r"accommodat", r"\brates?\b", r"federal funds",
                r"target range", r"tighten", r"\braise", r"\bhike", r"\bhold", r"\bcut", r"\blower", r"labou?r market",
                r"unemployment", r"expectations", r"outlook", r"\brisks?\b", r"appropriate", r"price stability", r"\bPCE\b",
                r"\bCPI\b", r"\bwages?\b", r"upside", r"downside"]
CONDITIONAL_START = re.compile(r"^(?:If|But if|Should|Otherwise|On the other hand|Alternatively|Conversely|However, if|"
                               r"In that case|In this case|Unless|Absent)\b", re.I)
NOT_PROSE = re.compile(r"https?://|^\d+\s|^See |^Board of Governors|^Federal Reserve Bank of .{0,40}\(\d{4}\)")


def strong(s: str) -> int:
    return sum(1 for p in STRONG if p.search(s))


def score(s: str) -> float:
    # Keyword density is capped so any stance sentence outranks any non-stance sentence (D27).
    return 10 * strong(s) + min(5, sum(len(re.findall(t, s, re.I)) for t in POLICY_TERMS))


def with_conditionals(sents: List[str], picked: List[int]) -> List[int]:
    """Add the other half of any conditional: neighbouring sentences that start a condition or an alternative."""
    out = set(picked)
    for i in picked:
        for j in (i - 2, i - 1, i + 1, i + 2):
            if 0 <= j < len(sents) and CONDITIONAL_START.search(sents[j]) and (
                    abs(j - i) == 1 or CONDITIONAL_START.search(sents[(i + j) // 2] if abs(j - i) == 2 else "")):
                out.add(j)
        if CONDITIONAL_START.search(sents[i]) and i + 1 < len(sents):
            out.add(i + 1)  # "If X, ..." is usually completed or contrasted by the next sentence
    return sorted(out)


def select(sents: List[str], n: int) -> List[str]:
    """Top-n sentences by stance-first score (minimum relevance), plus conditional partners, in original order."""
    ranked = sorted(range(len(sents)), key=lambda i: (-score(sents[i]), i))
    picked = [i for i in ranked[:n] if strong(sents[i]) or score(sents[i]) >= 3]
    return [sents[i] for i in with_conditionals(sents, picked)]


def strongest(sents: List[str], k: int) -> List[str]:
    """The k sentences with the clearest policy stance (at least one stance pattern)."""
    cands = [i for i in range(len(sents)) if strong(sents[i])]
    return [sents[i] for i in sorted(sorted(cands, key=lambda i: (-score(sents[i]), i))[:k])]


def conclusion(sents: List[str], k: int) -> List[str]:
    """The last k prose sentences (skipping footnotes and references)."""
    prose = [s for s in sents if not NOT_PROSE.search(s)]
    return prose[-k:]


# D28: what markets expect from upcoming meetings (pricing language plus a policy action or path).
MARKET = re.compile(r"\b(?:priced in|pricing in|priced|pricing|market-implied|odds|probability|futures|investors (?:expected|placed|anticipated|saw)|Desk survey)\b", re.I)
MARKET_ACTION = re.compile(r"\b(?:increase|hike|cut|reduction|tightening|easing|basis point|target range|policy (?:rate )?path|meeting)\b", re.I)


def market(sents: List[str]) -> List[str]:
    """Sentences about what markets price for policy (always included in the briefing)."""
    return [s for s in sents if MARKET.search(s) and MARKET_ACTION.search(s)]
