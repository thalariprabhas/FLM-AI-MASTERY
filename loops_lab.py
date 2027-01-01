"""
print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")
"""
for i in range(5):  # i represent the variable in loop
    print("Hello!")
#Part2
for i in range(0, 5):
    print(i,end=",")
for i in range(1,6):
    print(i,end=",")
for i in range(1,9,2):
    print(i,end=",")
for i in range(0, 26,5 ):
    print(i,end=",")
    
    
    
#Part3
word = "Python"
count=1
for letter in word:
    print(f"{count}: {letter}")
    count += 1
    
#part4
colors = ["red", "blue", "green", "yellow"]
for color in colors:
    print(f"I like {color}")

#Part5
count = 0

while count < 5:
    print(f"Count is {count}")
    count += 1

# The condition count < 5 keeps the loop running while count is less than 5.
# The line count += 1 increments count and prevents an infinite loop.


#Part6
"""A for loop is suitable when we know what collection we want to iterate through, such as looping through the colors list (red, blue, green) and printing each color.

A while loop is suitable when we want to repeat something as long as a condition is True, such as printing counts from 0 to 4 while count < 5."""

#Part7
for i in range(5):
    print(i)
for i in range(3):
    print(i)
for i in range(1,5):
    print(i)
    
    
#Part8
for number in range(3, 31, 3):
    print(f"Multiple of 3: {number}")
    
#Part9
for i in range(6, -3, -2):#Because print("Hello") is outside the for loop. It executes once before the loop starts.
    print(i)
       
#Part10

document_count = 5
processed = 0
max_documents = 10

# Step 1: Validate document count
if document_count < 1 or document_count > max_documents:
    print("Invalid document count")

else:
    print("Starting AI document processing...")

    # Step 2: Process documents
    for document in range(1, document_count + 1):
        print(f"Processing document {document}")

        # Step 3: Increase processed count
        processed += 1

    # Step 4: Display final count
    print(f"Total documents processed: {processed}")


# Step 5: Simulate three processing attempts
attempt = 0

while attempt < 3:
    attempt += 1
    print(f"Processing attempt: {attempt}")

print("All attempts completed")
