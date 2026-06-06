while True:

    print("\nUNIT CONVERTER")
    print("1. Kilometer to Meter")
    print("2. Celsius to Fahrenheit")
    print("3. Kilogram to Gram")
    print("4. Meter to Kilometer")
    print("5. Celsius to Kelvin")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        km = float(input("Enter kilometers: "))
        meter = km * 1000
        print("Meters =", meter)

    elif choice == "2":
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print("Fahrenheit =", fahrenheit)

    elif choice == "3":
        kg = float(input("Enter kilograms: "))
        gram = kg * 1000
        print("Grams =", gram)

    elif choice == "4":
        meter = float(input("Enter meters: "))
        km = meter / 1000
        print("Kilometers =", km)

    elif choice == "5":
        celsius = float(input("Enter temperature in Celsius: "))
        kelvin = celsius + 273.15
        print("Kelvin =", kelvin)

    elif choice == "6":
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid choice!")