students = []

# Add student function.
def add_student() :
	student_id = input("Enter student ID :")
	name = input("Enter student name :")
	age = input("Enter student age :")
	course = input("Enter student course :")
	
	student = {
	"id" : student_id,
	"name"  :name,
	"age"  : age,
	"course" : course
	}
	
	students.append(student)
	print(students)
	print("Student added successfully!")	
# View student function.
def view_student() :
	if len(students) == 0 :
		print("No students found!")
		return
	for student in students :
		print("ID :" , student["id"])
		print("Name :" , student["name"])
		print("Age :" , student["age"])
		print("Course :" , student["course"])
		print()	
			
# Search student function.
def search_student() :
    student_id = input("Enter Student ID to search: ")

    for student in students :
        if student["id"] == student_id :
            print("Student Found!")
            print(student)
            return
    print("Student not found!")
 
# Update student funtion.
def update_student() :
    student_id = input("Enter Student ID to update: ")

    for student in students :
        if student["id"] == student_id :
            student["name"] = input("Enter new name: ")
            student["age"] = input("Enter new age: ")
            student["course"] = input("Enter new course: ")

            print("Student updated successfully!")
            return
    print("Student not found!")
    
# Delete student function.
def delete_student() :
    student_id = input("Enter Student ID to delete: ")

    for student in students :
        if student["id"] == student_id :
            students.remove(student)
            print("Student deleted successfully!")
            return
    print("Student not found!")
	

while True :
	print("\n=====Student Management System=====")
	print("1. Add student.")
	print("2. View students.")
	print("3. Search student.")
	print("4. Update student.")
	print("5. Delete student.")
	print("6. Exit.")
	
	choice = input("Enter your choice  ( 1,6 ) :")

	if choice == "1" :
		add_student()

	elif choice == "2" :
		view_student()

	elif choice == "3" :
		search_student()

	elif choice == "4" :
		update_student()

	elif choice == "5" :
		delete_student()

	elif choice == "6" :
		print("THANK YOU!")
		break
		
	else :
		print("!!INVALID CHOICE!!")		