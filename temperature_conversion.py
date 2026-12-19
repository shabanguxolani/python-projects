
# Temperature Convertor 

while True:
    Temp = input("\nEnter the Temperature: ")
    try:
        Temp == float(Temp)
        break
    except Exception as error:
        print(error)

while True:
    convertor = input("Enter the conversion you want to convert to (Degrees: D, Fahrenheit: F): ").capitalize()
    if convertor in ("D", "F"):
        break
    else:
        print("Invalid conversion entered")

if convertor == "D":
    results = (float(Temp) - 32) / 1.8

elif convertor == "F":
    results = (float(Temp) * 1.8) + 32

print(f"Your Temperature in °{convertor} is: {results:.2f} °{convertor}\n")



