"""import math
def add(a, b):  
   return a +b
result = add(5, 3)
print(result)


def greet(name, greeting):
   return(f"{greeting}, {name}")
harp=greet(name = "Ade", greeting = "Hello")
print(harp)
   

def describe_pet(animal, name):
   return(f"I have a {animal} named {name}")
sharp=describe_pet(name = "Ade", animal = "dog")
print(sharp)

def add_all(*numbers):
 total = 0
 for num in numbers:
    total += num
 return total
print(add_all(10,20,30))


def display_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")
display_info(name="Ade", age=25, city="Lagos")


def get_min_max(numbers):
   return min(numbers), max(numbers)
minimum, maximum = get_min_max([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"min: {minimum}, max: {maximum}")"""
#import math

#def calculate_circle_area(radius):
   #return math.pi * radius**2
#print(f"Area1: {calculate_circle_area(5):.3f}")
#print(f"Area2: {calculate_circle_area(8):.3f}")
#print(f"Area3: {calculate_circle_area(10):.3f}")


#def calculate_bmi(weight_kg, height_m):
  # return weight_kg/(height_m**2)
#print(f"BMI:{calculate_bmi(70, 1.75):.2f}")


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Undefined"

def power(a, b):
    return a ** b

def modulus(a, b):
    return a % b

def floor_division(a, b):
    if b != 0:
        return a // b
    else:
        return "Undefined"

def get_user_input():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    return num1, num2

def calculator():
    num1, num2 = get_user_input()
    operation = input("Enter operation (+, -, *, /, **, %, //): ")

    if operation == "+":
        result = add(num1, num2)
    elif operation == "-":
        result = subtract(num1, num2)
    elif operation == "*":
        result = multiply(num1, num2)
    elif operation == "/":
        result = divide(num1, num2)
    elif operation == "**":
        result = power(num1, num2)
    elif operation == "%":
        result = modulus(num1, num2)
    elif operation == "//":
        result = floor_division(num1, num2)
    else:
        result = "Invalid operation"

    return result

# Run calculator multiple times using a for loop
times = int(input("How many calculations do you want to perform? "))

for i in range(times):
    print(f"\nCalculation {i + 1}")
    result = calculator()
    print("Result:", result)


"""class Calculator:
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        return a - b
    def multiply(self, a, b):
        return a * b
    
calc = Calculator()

print(calc.add(5, 3))
print(calc.subtract(10, 4))
print(calc.multiply(3, 7))"""