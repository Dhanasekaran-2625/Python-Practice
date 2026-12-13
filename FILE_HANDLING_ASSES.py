
# List Index Handling

students = ["Arun", "Kumar", "Shiva", "Priya", "Divya"]

try:
    index = int(input("Enter index number (0-4): "))

    print("Student Name:", students[index])

except ValueError:
    print("Invalid input! Please enter a number.")

except IndexError:
    print("Invalid index! Please enter between 0 and 4.")



# Student Details

name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

# Writing details into file
with open("student.txt", "w") as file:
    file.write("Student Name: " + name + "\n")
    file.write("Age: " + age + "\n")
    file.write("Course: " + course + "\n")

# Reading details from file
print("\nStudent Details:")

with open("student.txt", "r") as file:
    data = file.read()
    print(data)



# Multiple Lines

sentences = [
    "Python is easy to learn.",
    "I am learning Data Analytics.",
    "Pandas is a Python library.",
    "Machine Learning uses data.",
    "Practice makes us better."
]

# Writing 5 sentences into file
with open("notes.txt", "w") as file:
    for sentence in sentences:
        file.write(sentence + "\n")

# Reading all sentences
print("File Contents:")

with open("notes.txt", "r") as file:
    data = file.read()
    print(data)

# Counting total lines
with open("notes.txt", "r") as file:
    lines = file.readlines()
    print("Total number of lines:", len(lines))
