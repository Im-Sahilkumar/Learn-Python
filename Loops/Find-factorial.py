fact = int(input("enter a number: "))

if fact < 0:
  print("it is not factorial")
else:
  factorial = 1
  for i in range(1, fact + 1):
    factorial *= i
  print(f"The factorial of {fact} is {factorial}")
