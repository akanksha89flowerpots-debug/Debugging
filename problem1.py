temperature_fahrenheit = float(input("Enter temperature in Fahrenheit: "))

temperature_celsius = (temperature_fahrenheit - 32) * 5/9

print(f"Temperature in Celsius: {temperature_celsius:.1f}")

if temperature_celsius <= 0:
    print("Ice")
elif temperature_celsius <= 100:
    print("Liquid")
else:
    print("Gas")
