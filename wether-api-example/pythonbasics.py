import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200
#print(response.json())  # Print the JSON response
print("Hello, World!")

name = "mahesh"
print(f"Hello, {name}!")
print("*" * 20)
first_name = "mahesh"
last_name = "palle"  
full_name = f"{first_name} {last_name}"
print(f"Full Name: {full_name.upper()}") 

length = len(full_name)
print(f"Length of Full Name: {length}")

print("*" * 30)
temperature_celsius = 25
temperature_fahrenheit = (temperature_celsius * 9/5) + 32
if temperature_fahrenheit > 86:
    print(f"It's hot outside {temperature_fahrenheit}!")
elif temperature_fahrenheit < 50:
    print(f"It's cold outside {temperature_fahrenheit}!")
else:    print(f"The weather is moderate {temperature_fahrenheit}!")

print("*" * 20+ "  loops  started  " + "*" * 20)
for i in range(5):
    print(f"Iteration {i}")

for i in range(0, 10, 2):
        print(f"even number: {i}")

for i in range(1, 10, 2):
        print(f"odd number: {i}") 

colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")

print("*" * 20+ "  Lists  ended  " + "*" * 20)

# List with items
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, True, 3.14]

print(f"Number of fruits: {len(fruits)}")  # Get the number of items in the list

print(f"Count of 2 in numbers: {numbers.count(2)}")  # Count occurrences of 2