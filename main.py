import json
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

print("=" * 40)
print("      STUDENT MANAGEMENT SYSTEM      ")
print("=" * 40)

students = []


def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        students = []
load_students()

while True:
    print("\n1. Add student")
    print("2. view student")
    print("3. delete students")
    print("4. Edit student")
    print("5. Search student")
    print("6. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice =="1":
        name = input("enter the student's name: ")
        age = int(input("enter the student's age: "))
        branch = input("enter the branch: ")
        roll = input("enter the roll number: ")
        semester = int(input("enter the semester: "))
        
        students.append({
            "name" : name,
            "age" : age,
            "branch" : branch,
            "roll" : roll,
            "semester" : semester
            
        })
        save_students()
        
    elif choice == "2":
        if len(students) == 0:
            print("no students data found")
        else:
            for index, student in enumerate(students, start=1):
                print(f"[{student['name']}, {student['age']}, {student['branch']}, {student['roll']}, {student['semester']}]" )
                
                
    elif choice == "5":
        if len(students) == 0:
            print("no student data found")
        else:
            while True:
                print("\n1. Search by name")
                print("2. Search by roll number")
                print("3. back")
                search_choice = input("enter your choice: ")
                if search_choice == "1":
                    search_name = input("enter the name: ")
                    for student in students:
                        if student["name"].lower() ==  search_name.lower():
                            print("\nStudent Found")
                            print("-" * 30)
                            print(f"Name      : {student['name']}")
                            print(f"Age       : {student['age']}")
                            print(f"Branch    : {student['branch']}")
                            print(f"Roll      : {student['roll']}")
                            print(f"Semester  : {student['semester']}")
                            print("-" * 30)
                            break
                    
                           
                elif search_choice == "2":
                    search_roll = input("enter the roll: ")
                    for student in students:
                        if student["roll"] == search_roll:
                            print("\nStudent Found")
                            print("-" * 30)
                            print(f"Name      : {student['name']}")
                            print(f"Age       : {student['age']}")
                            print(f"Branch    : {student['branch']}")
                            print(f"Roll      : {student['roll']}")
                            print(f"Semester  : {student['semester']}")
                            print("-" * 30)
                            break
                    else:
                        print("no student found")
                elif search_choice == "3":
                    break
    elif choice == '4':
        
        if len(students) == 0:
            print("no student data found")
        else:
            search_by_roll=input("enter the roll number: ")
            for student in students:
                
                if student["roll"] == search_by_roll:
                    print("\nStudent Found")
                    while True:
                        print("\n1. edit name")
                        print("2. edit age")
                        print("3. edit branch")
                        print("4. edit semester")
                        print("5. back")
                        
                        edit_choice=input("enter your choice(1-5): ")
                        if edit_choice == "1":
                            new_name = input("enter the name: ")
                            student["name"] = new_name
                            print("name updated")
                            save_students()
                        elif edit_choice == "2":
                            new_age = int(input("enter the age: "))
                            student["age"] = new_age
                            print("age updated")
                            save_students()
                        elif edit_choice == "3":
                            new_branch = input("enter the branch: ")
                            student["branch"] = new_branch
                            print("branch updated")
                            save_students()
                        elif edit_choice == "4":
                            new_semester = int(input("enter the semester: "))
                            student["semester"] = new_semester
                            print("semester updated")
                            save_students()
                        elif edit_choice == "5":
                            break
            else:
                print("student not found")   
                         
    elif choice == "3":
        
        search_with_roll=input("enter the roll number: ")
        
        for student in students:
            if student["roll"] == search_with_roll:
                students.remove(student)
                print("student removed succesfully")
                save_students()
                break
        else:
            print("no student found")
                
    elif choice == "6":
        break
        
                
                
                
                
                              
                            
                            
                        
                        
                   
            
                           
                            
                    
                
        
                            
        
        
        
        
    
        
        
        