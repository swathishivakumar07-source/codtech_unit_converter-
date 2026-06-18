print("=== CODTECH UNIT CONVERTER ===")

while True:
    print("\n1. Kilograms to Pounds")
    print("2. Pounds to Kilograms") 
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilometers to Miles")
    print("6. Miles to Kilometers")
    print("7. Exit")
    
    choice = input("\nEnter choice 1-7: ")
    
    if choice == '1':
        kg = float(input("Enter Kg: "))
        print(f"Result: {kg} Kg = {kg * 2.20462:.2f} Pounds")
    elif choice == '2':
        lbs = float(input("Enter Pounds: "))
        print(f"Result: {lbs} Lbs = {lbs / 2.20462:.2f} Kg")
    elif choice == '3':
        c = float(input("Enter Celsius: "))
        print(f"Result: {c}°C = {(c * 9/5) + 32:.2f}°F")
    elif choice == '4':
        f = float(input("Enter Fahrenheit: "))
        print(f"Result: {f}°F = {(f - 32) * 5/9:.2f}°C")
    elif choice == '5':
        km = float(input("Enter Km: "))
        print(f"Result: {km} Km = {km * 0.621371:.2f} Miles")
    elif choice == '6':
        miles = float(input("Enter Miles: "))
        print(f"Result: {miles} Miles = {miles / 0.621371:.2f} Km")
    elif choice == '7':
        print("Thanks! Program finished da!")
        break
    else:
        print("Invalid da! 1-7 kulla podu")