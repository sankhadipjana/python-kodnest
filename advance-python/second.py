# Function to collect student details and append them to a text file
def add_stu():
  # Prompt the user for student details
  name = input("Enter student name: ")
  age = input("Enter student age: ")
  course = input("Enter course: ")

  # Open 'student.txt' in append mode ('a') so existing records aren't overwritten
  # 'with' automatically closes the file once the block finishes
  with open("students.txt", "a") as file:
    # Write the details as a comma-separated line ending with a newline character
    file.write(name + "," + age + "," + course + "\n")

  print("student added successfully")


# Function to read and display all stored student records
def display():
  try:
    # Open 'students.txt' in read mode ('r')
    # Note: Change this to 'student.txt' if you want to read the file created above
    with open("students.txt", "r") as file:
      data = file.read()  # Read the entire content of the file

    print("\nStudents record: ")
    print(data)

  # Handle the case where the file does not exist
  except FileNotFoundError:
    print("File does not exist")
  # Handle the case where the program lacks permission to access the file
  except PermissionError:
    print("Permission Denied")
  # Catch any other unexpected errors and print the error message
  except Exception as e:
    print("Error", e)


# Call add_stu() twice to add two student records
add_stu()
add_stu()

# Call display() to print the records
display()