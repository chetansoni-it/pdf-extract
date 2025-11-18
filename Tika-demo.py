from tika import parser

parsed = parser.from_file("example.pdf")
print(parsed["content"])