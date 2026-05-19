def greet():
    print("Hello, welcome to the build program!")
greet()

def check_weather(temperature_celsius):
    temperature_fahrenheit = (temperature_celsius * 9/5) + 32
    if temperature_fahrenheit > 86:
        print(f"It's hot outside {temperature_fahrenheit}!")
    elif temperature_fahrenheit < 50:
        print(f"It's cold outside {temperature_fahrenheit}!")
    else:
        print(f"The weather is  moderate {temperature_fahrenheit}!")
        return temperature_fahrenheit;

check_weather(35)  # Example usage