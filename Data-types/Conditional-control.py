# if else condtion
# x = int(input("enter the value: "))
# if x%2 == 0:
#     print("x is even number")
# else:
#     print("x is odd number")

# second example
# user = int(input("enter your age: "))
# if user >= 18:
#     print("yes you can vote")
# else:
#     print("not no you can't vote")

# # nested if condition
# x = int(input("enter the value: "))
# if x>50 and x<100:
#     if x%2 == 0:
#         if x>70 and x<100:
#             print("even")
#         else:
#             print("number is less than 70")
#     else:
#         print("odd")
# else:
#     print("out of range")

# second example
# x = int(input("enter the value: "))
# if x>50 and x<100:
#     if x%2 == 0:
#         print("even")
#     else:
#         print("odd")
# else:
#     print("out of range")



# nultiple condition

# x = int(input("enter your value"))
# if x == 1:
#     print("sunday")
# elif x == 2:
#     print("monday")
# elif x == 3:
#     print("tuesday")
# elif x == 4:
#     print("wed")
# else:
#     print("no choise")


# create a simple calculotar using conditional operators
x = int(input("enter the value"))
a = int(input("enter first vlue"))
b = int(input("enter second value"))
if x<=4 and x>=1:
    if x == 1:
        z = a+b
        print(z)
    elif x == 2:
        z = a-b
        print(z)
    elif x == 3:
        z = a*b
        print(z)
    elif x == 4:
        z = a/b
        print(z)
    else:
        print("exit")
else:
    print("no choice")


