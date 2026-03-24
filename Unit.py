def length_converter():
    print("\nLength Converter")
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")
    choice = int(input("Choose option: "))
    value = float(input("Enter value: "))

    if choice == 1:
        print("Result:", value / 1000, "km")
    elif choice == 2:
        print("Result:", value * 1000, "m")
    else:
        print("Invalid choice")

def weight_converter():
    print("\nWeight Converter")
    print("1. Kg to Grams")
    print("2. Grams to Kg")
    choice = int(input("Choose option: "))
    value = float(input("Enter value: "))

    if choice == 1:
        print("Result:", value * 1000, "g")
    elif choice == 2:
        print("Result:", value / 1000, "kg")
    else:
        print("Invalid choice")

def temp_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = int(input("Choose option: "))
    value = float(input("Enter value: "))

    if choice == 1:
        print("Result:", (value * 9/5) + 32, "F")
    elif choice == 2:
        print("Result:", (value - 32) * 5/9, "C")
    else:
        print("Invalid choice")

# Main Menu
print("UNIT CONVERTER")
print("1. Length")
print("2. Weight")
print("3. Temperature")

option = int(input("Select category: "))

if option == 1:
    length_converter()
elif option == 2:
    weight_converter()
elif option == 3:
    temp_converter()
else:
    print("Inv
