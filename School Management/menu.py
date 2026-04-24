students = {}
subjects = [" Python", "OOPs", "TAFL", "TC", "Laser", "OS"]
def add_result():
    marks =[]
    roll_no = int(input("Enter Student Roll No :"))
    if roll_no in students :
        print("Student Already Exist")
        return
    for subject in subjects:
        m = int(input(f"Enter Marks Of {subject} : "))
        marks.append(m)
    students[roll_no] = marks
    print("Result Added!! ")
 

def update_result():
    roll_no = int(input(f"Enter Student Roll No :"))
    if roll_no not in students:
        print("Invalid roll no.")
        return
    for index,name in enumerate(subjects) :
        print(f"{index+1}:{name}")
    choice = int(input("Enter Your Choice : "))
    if choice >0 and choice<=6:
        updated_marks = int(input(f"Enter Marks for {subjects[choice-1]}"))
        students[roll_no][choice-1]=updated_marks
        print("Marks Updated !!")

    else :
        print("Invalid Choice!")
        return
    
def delete_result():
     roll_no = int(input("Enter Student roll no to delete"))
     if roll_no not in students:
         print(f" Student '{roll_no}'not found!!\n")
         return
     confirm = input(f"Are you sure you want to delete '{roll_no}'?(yes/no):")
    
     if confirm.lower() == "yes":
         del students[roll_no]
         print(f"student '{roll_no}  ' deleted Successfully!\n")
     
     
     
     
     
def show_result():
    print("Roll NO. ", end="")
    for roll_no, marks in students.items():

        print(f"{roll_no:<15}", end = "")
    for mark in marks :
        print(f"{mark:<10}", end="")
              


def search_result():
    pass
while True:
    print("Menu")
    print("1: Add New Result")
    print("2: Update a Result")
    print("3: Delete a Result")
    print("4: Show All Result")
    print("5: Search a Result")
    print("6: Exit")
    choice= input("Enter Your Choice")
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
        break
    else :
        print("Invalid Choice")
    