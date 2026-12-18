# Weight Convertor 

constant = 2.205

while True:
    weight = input("\nEnter the weight: ")
    try:
        weight == float(weight)
        break
    except Exception as error:
        print(error)

while True:
    convertor = input("Enter the conversion you want to convert to (kg, lb): ").lower()
    if convertor in ("kg", "lb"):
        break
    else:
        print("Invalid conversion entered")

if convertor == "kg":
    results = float(weight) / constant

elif convertor == "lb":
    results = float(weight) * constant

print(f"Your weight in {convertor} is: {results:.2f} {convertor}\n")