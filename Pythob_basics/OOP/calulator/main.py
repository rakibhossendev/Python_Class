class Calculator:
    def __init__(self,number1,number2):
        self.number1 = number1
        self.number2 = number2
    
    def sum(self):
        print(f"{self.number1} + {self.number2} =  {self.number1 + self.number2}") # 10 + 2 = 12
    
    def subtract(self):
        print(f"{self.number1} - {self.number2} =  {self.number1 - self.number2}")

    def multi(self):
        print(f"{self.number1} x {self.number2} =  {self.number1 * self.number2}")
    
    def division(self):
        print(f"{self.number1} / {self.number2} =  {self.number1 / self.number2}") 




print("\n-----------------")
print("You an only calculate +,-,x,/")

number1 = int(input("Enter number1: "))
operator = input("\nEnter operator: ")
number2 = int(input("\nEnter Number2: "))

c1 = Calculator(number1,number2)


if operator == "+":
    c1.sum()

elif operator == "-":
    c1.subtract()

elif operator == "x":
    c1.multi()

elif operator == "/":
    c1.division()

else: 
    print("Please Input an operator!!!!!!!!!!!!!!!!")


