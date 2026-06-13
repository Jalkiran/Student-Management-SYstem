from student import Student
class Student_Management_System:
    def __init__(self):
        self.student=[]
    def add_student(self):
        student_id=int(input('s_id:'))
        name=input('Name:')
        age=int(input('Age:'))
        marks=int(input('Marks:'))
        s=Student(student_id,name,age,marks)
        self.student.append(s)

