#2_numbers.py

#Question 1: Function that formats 145 using 'o'
def format_number(number, code):
    return format(number, code)

result = format_number(145, 'o')
print("Formatted result:", result) 
# Representation used: Octal (base 8), because 'o' is the octal format code

# Question 2: Area of the circular pond + bonus water amount
Radius_of_pond, pi = 84, 3.14 
Area_of_pond = pi*(Radius_of_pond**2)
print(f"Area of Pond is {Area_of_pond} meter^2")
#If there is exactly 1.4 liters of water in a square meter
print(f"Total water in pond = {int(1.4* Area_of_pond)} liters ")

# Question 3: Speed in meters per second 
distance, time_in_minutes = 490,7
time_in_seconds = time_in_minutes*60
Speed= int(distance/time_in_seconds) # int() cuts off the decimals (exact speed~1.17)
print(f"Speed to cross street  = {Speed} m/sec")
