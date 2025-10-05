class Student:
    student_dictionary={}
    school_name='XYZ'
    def __init__(self):
        self.roll_no=input("\n\tEnter the studentrollnumber:")
        self.name=input("\tenter the student name:")
        self.phone_number=input("\tEntr the student Phone number:")
        self.address=input("\tEnter the student address:")
        student_class=input("\t Enter the student Class[ex: 1 2 3 4 5 6 7 8 9]")
        if student_class in StudentClass.classes:
            StudentClass.classes[student_class].studentList.append(self)

        else:
            new_class=StudentClass(student_class)
            new_class.studentList.append(self)
            StudentClass.classes[student_class]=new_class
        self.student_class= StudentClass.classes[student_class]
        print('\nStudent Added Successfully')
        self.getStudent()

def getStudent(self):
    print('\n--StUDENT DETAILS---\n')
    print('\tRollnumber:',self.roll_no)
    print('\tName:',self.name)
    print('\tAdress:',self.address)
    print('\tPhoneNumber:',self.phone_number)
    print('\tClass:',self.student_class.name)
    print('\tSchool Name:XYZ')
def updateStudent(self):
    print('\t\tselect option to update student details\n')
    print('\t\t\t1) To change Student name')
    print('\t\t\t3) To Change Student Phone number')
    print('\t\t\t4) To change Student Address')
    print('\t\t\t1) To Change Student class\n')
    option=input('\t\tEnter any above given option:')
    print()

    if option in ['1','2','3','4']:
        if option=='1':
           self.name=input("\t\tEnter the student new name:")
           print("\n\t\t Student Name Changed Succesfully\n")
        elif option=='2':
            self.phone_number=input("\t\tEnter the Student New Phone number:")
            print("\n\t\t Student Phone Number Changed Successully")
        elif option=='3':
            self.address=input("\t\t\tEnter the student New Address:")
            print("\n\tStudent Address Changed Succesfully\n")
        else:
            new_class=input("\t\tEnter the student New Class Name:")
            self.student_class.studentList.remove(self)
            try:
                self.student_class=StudentClass.classes[new_class]
                self.studnet_class.studentList.append(self)
            except:
                addClass=StudentClass(new_class)
                self.student_class=addClass
                addClass.studentList.append(self)
            print("\n\t\tStudent Class Changed successfully\n")    

    else:
        print("\n\t\tYou have choose wrong option")

    @classmethod   
    def updateSchoolName(cls,new_school_name):
        cls.school_name=new_school_name
    @classmethod
    def getTotalStudentCount(cls):
        return len(cls.student_dictionary)  
    




class StudentClass:
    classes={}
    def __init__(self,name):
        self.name=name 
        StudentClass.classes[name]=self 
        self.studentList=[]
def main():
    print('---Welcome to {Student.school_name} school---\n')
    print('\t1) To get student details')
    print('\t2)  To Add New Student')
    print('\t3) To remove student')
    print('\t4)  To update student details')
    print('\t5) To update school name')
    print('\t6) To get number of students in a school')
    print('\t7)  To get all students details')
    print('\t8) To get student details')
    print('\t9) To get any cLass Student details')

    option=input("enter any above option")
    print()
    if option=='1':
        roll_no=input("\tenter the RollNumber of a student:")
        try:
            Student.student_Dictinoary[roll_no].getstudent()
        except:
            print("\t\t You have entered the wrong roll number")
    elif option=='2':
        new_student=Student()
        Student.student_dictinoary[new_student.roll_no]=new_student
    elif option=='3':
        roll_no=input("\tenter the RollNumber of a student:")
        try:
            student=Student.student_dictionary.pop(roll_no)
            student.student_class.studentlist.remove(student)
        except:
            print("\t No Student there to delete")
    elif option=='4':
        roll_no=input("\tenter the RollNumber of a student:")
        print()
        try:
            student.student_Dictionary[roll_no].updateStudent()
        except:
            print("\n\t\t You have enter the wrong rollnumber")    
    elif option=='5':
        new_school_name =input('\tEnter the School Name:')
        Student.updateSchoolName(new_school_name)
        print("School name changed successfully")
    elif option=='6':
        print("total number of students in school:",Student.getTotalStudentsCount())

    elif option=='7':
        if Student.student_dictionary:
            print("Total Number of students in school:",Student.getTotalStudentsCount())
            print('\n Total students List with details\n')
            for sNo,student in enumerate(Student.student_Dictionary.values()):
                print("Student-",sNo+1)
                student.getStudent()
                print()
        else:
            print('\t No students there')        
    
    elif option=='8':
        try:
           students=StudentClass.classes[input('\tEnter the class name:')]
           print("\nStudents of class-",students.name)
           print(f"\n Total number of students in class{students.name}:{len(students.studentList)}")
           print()
           for sNo,student in enumerate(Student.studentList):
                print("Student-",sNo+1)
                student.getStudent()
                print()
        except:
            print("\t You entered wrong class name or no students there")
                 
if __name__ =='__main__':
    option='y'
    while option=='y':
        main()
        option =input("\n Do you want to continue[y/n?]:")
        print()


