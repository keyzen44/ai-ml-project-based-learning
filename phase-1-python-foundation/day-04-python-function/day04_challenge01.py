# Exercise 1- greeting function

def greet_user(name="alice"):
    print("Hello",name,"\n")

greet_user()
greet_user(input("enter student name "))

# Addition function
def add_number(a,b):
    return a+b

print("C = ",add_number(2,3))

# Exercise 3- Even or odd
def even_or_odd(number):
    if number%2==0:
        num="even"
    else :
        num="odd"

    return num

answer=even_or_odd(11)
print(answer)

