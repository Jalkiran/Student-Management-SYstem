from student import Student
class Student_Management_System:
    def __init__(self):
        self.students=[]
    def add_student(self):
        student_id=int(input('S_id:'))
        name=input('Name:')
        age=int(input('Age:'))
        marks=int(input('Marks:'))
        s=Student(student_id,name,age,marks)
        self.students.append(s)
        print('Student added!\n')

    def view_students(self):
        if not self.students:
            print('No Student Found\n')
            return
        for s in self.students:
            print('---Student Details---')
            print(f'S_id:{s.student_id}')
            print(f'Name:{s.name}')
            print(f'Age:{s.age}')
            print(f'Marks:{s.marks}\n')

    def search_student(self):
        student_id=int(input('S_id:'))
        found=False
        for s in self.students:
            if student_id==s.student_id:
                found=True
                print('---Student found!---\n')
                print(f'S_id:{s.student_id}')
                print(f'Name:{s.name}')
                print(f'Age:{s.age}')
                print(f'Marks:{s.marks}\n')
                break  
        if not found:
            print('---Student Not Found!---\n')
    
    def update_marks(self):
        student_id=int(input('S_id:'))
        found=False
        for s in self.students:
            if student_id==s.student_id:
                found=True
                print('---Student found!---\n')
                updated_marks=int(input('Enter new marks:'))
                s.marks=updated_marks
                print('\n---Updated Student---')
                print(f'S_id:{s.student_id}')
                print(f'Name:{s.name}')
                print(f'Age:{s.age}')
                print(f'Marks:{s.marks}\n')
                break
        if not found:
            print('Student Not Found!\n')
    def delete_student(self):
        student_id=int(input('S_id:'))
        found=False
        for s in self.students:
            if student_id==s.student_id:
                found=True
                self.students.remove(s)
                print('---Student Deleted Successfully!---\n')
                break
        if not found:
            print('---Student not found---\n')
    def highest_marks_student(self):
        if not self.students:
            print('No Student Found!\n')
            return
        topper=self.students[0]
        for s in self.students:
            if s.marks>topper.marks:
                topper=s
        print('---Topper---')
        print(f'S_id:{topper.student_id}')
        print(f'Name:{topper.name}')
        print(f'Age:{topper.age}')
        print(f'Marks:{topper.marks}\n')
