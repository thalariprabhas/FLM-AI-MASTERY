
service_active = True
question = input("Enter question: ")
max_characters = 80

# Clean the question
cleaned_question = question.strip()

# Count cleaned characters
question_length = len(cleaned_question)

print("Cleaned question length:", question_length)

# Decision making
if not service_active:
    print("Service unavailable")

elif question_length == 0:
    print("Question cannot be empty")

elif question_length > max_characters:
    print("Question too long")

else:
    print("Question accepted")
