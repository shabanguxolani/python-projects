# Calculator

while True:
  num1 = input("\nEnter the first number: ")
  try:
    num1 = float(num1)
    break
  except Exception as error:
    print(f"Enter a number to proceed with calculation, The value you entered is invalid: {error}")

while True:
  operator = input("Enter the operator (+, -, *, /): ")

  if operator in ["+","-","*","/"]:
    break
  else:
    print("Invalid operator, Please choose from (+, -, *, /) to proceeed")

while True:
  num2 = input("Enter the second number: ")
  try:
    num2 = float(num2)
    break
  except Exception as error:
    print(f"Enter a number to proceed with calculation, The value you entered is invalid: {error}")

if operator == "+":
  results = float(num1) + float(num2)

elif operator == "-":
  results = float(num1) - float(num2)

elif operator == "*":
  results = float(num1) * float(num2)

elif operator == "/":
  results = float(num1) / float(num2)

print(f"Your results for the your calculation: {results:.2f}\n")