# If Condition - Task 1
#------------------------

#Program 1: BMI category
'''Height = float(input("Enter your height in meters: "))
Weight = int(input("Enter your weight in kilograms: "))
BMI = Weight/Height**2
if 18.5 <= BMI <=25:
    print("Normal")
elif BMI < 18.5:
    print("Underweight")
elif  25 < BMI <= 29:
    print("Overwwight")
else:
    print("Obesity")'''

#Program 2: which country is a city in 
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
city = input("Enter a city name: ").strip().title()
if city in Australia:
    print(f"{city} is in Australia")
elif city in UAE:
    print(f"{city} is in UAE")
elif city in India:
    print(f"{city} is in India")
else:
    print(f"{city} not found")

#Program 3: do two cities share a country
city1 = input("Enter the first city: ").strip().title()
city2 = input("Enter the second city: ").strip().title()
if city1 in India and city2 in India:
    print("Both cities are in India")
elif city1 in Australia and city2 in Australia:
    print("Both cities are in Australia")
elif city1 in UAE and city2 in UAE:
    print("Both cities are in UAE")
else:
    print("They don't belong to the same country")
