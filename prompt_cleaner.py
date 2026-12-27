raw_prompt = "   EXPLAIN Python   python   " 
print(raw_prompt)
print(len(raw_prompt))
clean_prompt = raw_prompt.strip().lower()
clean_prompt = clean_prompt.replace("python", "ai")
print(clean_prompt)
print(len(clean_prompt))
print(clean_prompt.split().count("ai"))
print(clean_prompt.startswith("explain"))# The main reason we used split here We want to count the complete word ai, not the letters ai inside another word like explain