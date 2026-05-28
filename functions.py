print("Functional Programming Example")


# Simple Function
def greet(name):
    return f"Hello, {name}"


print(greet("Bijal"))


# Function with Return Type
def add(a, b):
    return a + b


result = add(10, 5)
print("Addition:", result)


# *args Example
def total_numbers(*numbers):
    return sum(numbers)


print("Sum using *args:", total_numbers(1, 2, 3, 4, 5))


# **kwargs Example
def student_info(**info):
    for key, value in info.items():
        print(key, ":", value)


student_info(name="Bijal", course="MCA", city="Rajkot")


# Lambda Function
square = lambda x: x * x

print("Square:", square(5))