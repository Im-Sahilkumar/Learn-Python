#fact = int(input("enter a number: "))

#if fact < 0:
 # print("it is not factorial")
#else:
 # factorial = 1
  #for i in range(1, fact + 1):
   # factorial *= i
  #print(f"The factorial of {fact} is {factorial}")


# 2nd method to find factorial.

x=int(input("enter the value"))

total =1
for i in range (x, 0, -1) :
  total = total*i
  
print(total)