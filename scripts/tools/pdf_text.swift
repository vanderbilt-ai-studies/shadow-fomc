// Print the text of a PDF using macOS PDFKit: swift scripts/tools/pdf_text.swift <file.pdf>
import Foundation
import PDFKit

guard CommandLine.arguments.count == 2, let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])) else {
    FileHandle.standardError.write("usage: pdf_text.swift <file.pdf>\n".data(using: .utf8)!)
    exit(1)
}
var pages: [String] = []
for i in 0..<doc.pageCount {
    pages.append(doc.page(at: i)?.string ?? "")
}
print(pages.joined(separator: "\n\u{000C}\n"))
