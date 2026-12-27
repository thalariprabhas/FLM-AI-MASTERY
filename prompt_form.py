topic = input("Enter topic: ")
audience = input("Enter audience: ")
tone = input("Enter tone: ")

prompt = f"Explain {topic} to {audience} in a {tone} tone."

cleaned_prompt = prompt.strip()

print("Prompt:", cleaned_prompt)
print("Character count:", len(cleaned_prompt))