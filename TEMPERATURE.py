def convert_temp():
    try:
        value = float(input("Enter temperature value: "))
        unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").strip().upper()
        if unit == 'C':
            result =value* 9/5 +32
            print(f"{value}°C is {result:.2f}°F")
        elif unit == 'F':
            result = (value - 32) * 5/9
            print(f"{value}°F is {result:.2f}°C")
    except ValueError:
        print("Invalid input. Please enter a numeric value for temperature.")
if __name__ == "__main__":
    convert_temp()


