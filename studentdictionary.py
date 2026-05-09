student_data = {"id1":{"name":"Furat","class":"VIII","subject_integration":"English,Math,Science,Coding"},
"id2":{"name":"Alex","class":"VI","subject_integration":"History,Chemistry,Math"},
"id3":{"name":"Lily","class":"X","subject_integration":"French,"}}
results = {}
seen_key = []
for studentid, details in student_data.items():
    unique_key = (details["name"],details["class"],details["subject_integration"])
    if unique_key not in seen_key:
        seen_key.append(unique_key)
        results[studentid]= details
for k,v in results.items():
    print(k,":",v)