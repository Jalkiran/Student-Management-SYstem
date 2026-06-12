class Student:
    def __init__(self,student_id,name,age,marks):
        self.student_id=student_id
        self.name=name
        self.age=age
        self.marks=marks
s1=Student(1,'Jelly',18,90)
print(s1.name)
print(s1.marks)