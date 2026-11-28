class Student:
    def __init__(self,student_id,name,age,cgpa):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.cgpa = cgpa

    def show_data(self): # add two number
        print("Student Id: ",self.student_id)
        print("Name: ",self.name)

s1 = Student(322111,"Rahul",13,4.00)
s1.show_data()
# Object.methodName / function name

# def add(a,b):
#     print("sum = ", a + b)


# add(1,2)



class Calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    
    def result(self):
        sum = self.a + self.b
        print(sum)

    

res1 = Calculator(3,4)
res1.result()