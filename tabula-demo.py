import tabula

# Extract tables into a list of DataFrames
tables = tabula.read_pdf("example.pdf", pages="all", multiple_tables=True)
for df in tables:
    print(df)