import camelot

tables = camelot.read_pdf("example.pdf")
for table in tables:
    print(table.df)