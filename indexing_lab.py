#Assignment 07 — Indexing and Slicing
text = "PYTHON" #012345
print(text[-1]) # N
print(text[0]) # P
print(text[2]) # T
print(text[-2]) # H


#Part 2 — Extract text using slices
text = "PYTHON"
print(text[0:3]) # PYT
print(text[3:6]) # HON
print(text[0:2]) # PY
print(text[2:]) # THON
print(text[0:5:2])
print(text[-1:0:-1]) # NOHTYP

#Part 3 — Debug indexing mistakes
text="AI"
print(text[2])# These will raise an error there is no index 2 in the given value in variable text
print(text[1])
text="AI"
print(text[0:2])
print(text[0:10])

#Part 4 — Extract a structured identifier
request_id = "AI-2026-0042"
print(request_id[0:2]) # AI
print(request_id[3:7]) # 2026
print(request_id[8:12]) # 0042

request_id="ML-2027-0199"
print(request_id[0:2])
print(request_id[3:7])
print(request_id[8:12])



