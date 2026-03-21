from Vector_Store import search, ingest

ingest("agriwatch_guide.pdf")
results = search("how does AgriWatch detect diseases")
print(results)