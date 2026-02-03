student = "===== student Management System ====="
student_details = {}
while True:
    print(student)
    print(" 1. Add a new student")
    print(" 2. View all students")
    print(" 3. Update student details")
    print(" 4. Delete a student")
    print(" 5. Exit")
    print("====================================================================")
    choice = int(input("enter your choice:"))

    if choice == 1:
        num = int(input("enter the number of students to add:"))
        for i in range(num):
            id = int(input("enter the student ID:"))
            t=True
            if id in student_details:
                print(" Error: student ID already exists!")
                t=False
            if(t==True):
                name = input("enter the student Name:")
                age = int(input("enter the student Age:"))
                course = input("enter the student course:")
                mark = int(input("enter the student Mark:"))
                student_details[id] = [name, age, course, mark]
                print("student detials added successfully")
    elif choice == 2:
        if not student_details:
            print("no data in student_details")
        else:
            print(student_details) 
    elif choice == 3:
        id = int(input("enter the student ID:"))
        name = input("enter the student Name:")
        age = int(input("enter the student Age:"))
        course = input("enter the student course:")
        mark = int(input("enter the student Mark:"))
        student_details[id] = [name, age, course, mark]
        print("student detials updated successfully")
    elif choice == 4:
        id = int(input("enter the student ID:"))
        del student_details[id]
        print("student detials removed successfully")
    elif choice==5:
        print("Exit")
    break
