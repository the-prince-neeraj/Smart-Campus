def student_register():
    #empty list for student details
    student_list = []

    #no. of students
    num_students = int(input("Number of students:"))

    #collecting student details
    for i in range(num_students):
        print(f"\n--- Entering details of Student {i + 1} ---")
    
    
        student_dict = {}
    
    # input for dictionary
        student_dict["Name"] = input("Enter name: ")
        student_dict["Branch"] = input("Enter branch (e.g., CSE): ")
        student_dict["Score"] = input("Enter score: ")
    
   #adding for list
        student_list.append(student_dict)


# writing details in file
    with open("student_details.txt", "w") as file:
        file.write(f"Name,branch,score\n")
        for i in range(num_students):
            file.write(f"{student_list[i]}\n")
    
    print("\n--- Students Data successfully saved! ---\n")




#course registration
def course_register():
    courses = []   
    max_courses = 5 
    print("=== Course Enrollment System ===") 
    while True: 
        if len(courses) >= max_courses: 
            print("Maximum course limit reached!") 
            break 
        course_name = input("Enter course name (or 'done' to finish): ") 
        if course_name.lower() == "done": 
            break 
        credits = input("Enter credit value: ") 
    
        if not credits.isdigit(): 
            print("Invalid credit value! Skipping entry...") 
            continue 
        credits = int(credits) 
        if credits <= 0: 
            print("Credit must be positive! Skipping entry...") 
            continue 
 

        courses.append((course_name, credits)) 
        print(f"\nCourse '{course_name}' with {credits} credits added.\n") 

    print("\n--- Enrollment Report ---") 
    for course, credit in courses: 
        print(f"Course: {course}, Credits: {credit}") 
    print("\nTotal courses enrolled:", len(courses))



#fee calulation

def fee_calculation(tuition_fee, hostel_fee=0, transportation_fee=0):
    total_fee = tuition_fee + hostel_fee + transportation_fee
    return total_fee 

def fee_category():
    while True:
            print("\n--- Fee Category ---")
            print("1.Only Tuition")
            print("2.Tuition + Hostel")
            print("3.Tuition + Hostel + transport")
            print("4.Return back")
            choice2=int(input("\nEnter your choice:"))
            if choice2==1:
                tuition = 50000
                total1 = fee_calculation(tuition)
                print("\nTotal Fee (Tuition only):", total1)
                
            elif choice2==2:
                tuition = 50000
                hostel = 30000
                total2 = fee_calculation(tuition, hostel_fee=hostel)
                print("\nTotal Fee (Tuition + Hostel):", total2)

            elif choice2==3:
                tuition = 50000
                hostel = 30000
                transport = 10000
                total3 = fee_calculation(tuition, hostel_fee=hostel, transportation_fee=transport)
                print("\nTotal Fee (Tuition + Hostel + Transport):", total3)

            elif choice2==4:
                break
            else:
                print("Entered wrong choice")

#printing student details from file
def student_records():
    with open("student_details.txt", "r") as file:
        file_content = file.read()

    print("Students records stored in the file:")
    print(file_content)


#adding new student
def add_student():
    student_list=[]

    student_dict = {}
    
    # input for dictionary
    student_dict["Name"] = input("Enter name: ")
    student_dict["Branch"] = input("Enter branch (e.g., CSE): ")
    student_dict["Score"] = input("Enter score: ")
    
   #adding for list
    student_list.append(student_dict)


    with open("student_details.txt", "a") as file:
        file.write(f"{student_dict}")




print("\n=== Welcome to Smart Campus ===")

while True:
    print("\n---MENU---")
    print("1.Student registration")
    print("2.Course registration")
    print("3.New Student register")
    print("4.Fee calculation")
    print("5.Student Records")
    print("7.Exit")
    
    choice=int(input("\nEnter your choice : "))

    if choice==1:
        student_register()

    elif choice==2:
        course_register()

    elif choice==3:
        add_student()

    elif choice==4:
        fee_category()
        
    elif choice==5:
        student_records()

    elif choice==7:
        print("\n--Thank You--")
        break



        
    else:
        print("Entered wrong choice try again")





