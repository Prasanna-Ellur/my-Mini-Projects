class student:
    def __init__(self,roll_no,name):
        self.name=name
        self.rollno=roll_no
        self.__marks={}
    def add_marks(self,subject,marks):
        self.__marks[subject]=marks
    def get_marks(self):
        return self.__marks    

    def  avarage(self):
        return (sum(self.__marks.values()))/len(self.__marks)  
        

    def is_pass(self):  
        failed_subjects = [subject for subject, mark in self.__marks.items() if mark < 35]
        if failed_subjects:
            print(f"you have failed in {', '.join(failed_subjects)}")
        else:
            print("CONGRATS")
            print("passed in all subjects ")  
    def grade(self):
        avg = self.avarage()
        if avg>=90:
            print("you have secured grade A ")
        elif avg>80:
            print("you have secured grade B ")
        elif avg>60:
            print("you have secured a grade C ")
        elif avg>35:
            print("you have secured a grade D ")     
        else:
            print("you have to write the exam again ")  


class report_card:

             
    def generate(self,student):
        print(f"{student.name}")
        print(f"{student.rollno}")
        print(f"marks are {student.get_marks()}")
        print(f"average marks are {student.avarage()}")
        student.is_pass()
        student.grade()
s1=student("prasanna",20)
s1.add_marks("maths",98)
s1.add_marks("english",85)
s1.add_marks("physics",92)
s1.add_marks("chemistry",34)
s1.add_marks("cs",92)
s1.add_marks("kannada",95)
r = report_card()
r.generate(s1)



            

    

