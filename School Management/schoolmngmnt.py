
students = {}
subjects = ["Python", "OOPs", "TAFL", "TC", "Laser", "OS"]

def add_result():
    marks = []
    roll_no = int(input("Enter Student Roll No: "))
    
    if roll_no in students:
        print("Student Already Exists")
        return
    
    for subject in subjects:
        m = int(input(f"Enter Marks of {subject}: "))
        marks.append(m)
    
    students[roll_no] = marks
    print("Result Added!!")


def update_result():
    roll_no = int(input("Enter Student Roll No: "))
    
    if roll_no not in students:
        print("Invalid Roll No.")
        return
    
    for index, name in enumerate(subjects):
        print(f"{index+1}: {name}")
    
    choice = int(input("Enter Your Choice: "))
    
    if 1 <= choice <= len(subjects):
        updated_marks = int(input(f"Enter Marks for {subjects[choice-1]}: "))
        students[roll_no][choice-1] = updated_marks
        print("Marks Updated!!")
    else:
        print("Invalid Choice!")


def delete_result():
    roll_no = int(input("Enter Student Roll No to delete: "))
    
    if roll_no not in students:
        print("Student not found!!")
        return
    
    confirm = input("Are you sure you want to delete? (yes/no): ")
    
    if confirm.lower() == "yes":
        del students[roll_no]
        print("Student deleted successfully!")


def show_result():
    if not students:
        print("No records found!")
        return
    
    print("\nRoll No", end="\t")
    for sub in subjects:
        print(sub, end="\t")
    print()
    
    for roll_no, marks in students.items():
        print(roll_no, end="\t")
        for mark in marks:
            print(mark, end="\t")
        print()


def search_result():
    roll_no = int(input("Enter Roll No to search: "))
    
    if roll_no not in students:
        print("Student not found!")
        return
    
    print(f"\nResult for Roll No {roll_no}:")
    for i in range(len(subjects)):
        print(f"{subjects[i]}: {students[roll_no][i]}")


# Main Menu Loop
while True:
    print("\n===== MENU =====")
    print("1: Add New Result")
    print("2: Update a Result")
    print("3: Delete a Result")
    print("4: Show All Results")
    print("5: Search a Result")
    print("6: Exit")
    
    choice = input("Enter Your Choice: ")
    
    if choice == "1":
        add_result()
    elif choice == "2":
        update_result()
    elif choice == "3":
        delete_result()
    elif choice == "4":
        show_result()
    elif choice == "5":
        search_result()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid Choice")