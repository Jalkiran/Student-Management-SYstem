from management import Student_Management_System
sms=Student_Management_System()
while True:
    print('---Menu---')
    print('1.Add Student')
    print('2.View Student')
    print('3.Search Student')
    print('4.Update Marks')
    print('5.Delete Student')
    print('6.Find Topper')
    print('7.Exit\n')
    choice=int(input('Enter your choice:'))
    if choice==1:
        sms.add_student()
    elif choice==2:
        sms.view_students()
    elif choice==3:
        sms.search_student()
    elif choice==4:
        sms.update_marks()
    elif choice==5:
        sms.delete_student()
    elif choice==6:
        sms.highest_marks_student()
    elif choice==7:
        print('GoodBye!')
        break
    else:
        print('Invalid Input')
