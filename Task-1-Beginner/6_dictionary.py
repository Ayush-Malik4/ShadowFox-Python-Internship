# Dictionary - Task 1
#---------------------

#Program 1: names and their lengths
Friends = ['Aditya', 'Sumit Verma', 'Bibhay Tiwari', 'Kunal Ojha', 'Rahul', 'Kartik', 'Rashmi Ranjan']

Friends_tuple = []                       
for name in Friends:
    Friends_tuple.append((name, len(name)))   

print("Friends list:", Friends)
print("\nName and length tuples:")
for t in Friends_tuple:
    print(t)

#Program 2 (trip expenses)
My_expenses = {
"Hotel": 1500,
"Food": 950,
"Transportation": 600,
"Activities": 3000,
"Miscellaneous": 1000
}
partners_expenses ={
"Hotel": 2000,
"Food": 950,
"Transportation": 800,
"Activities": 2500,
"Miscellaneous": 900
}

print("\n", My_expenses)
print("", partners_expenses)
My_total= sum(My_expenses.values())   # Total expenses for each of us
partner_total = sum(partners_expenses.values())
print("My Total Expenses: ",My_total)
print("Patner's Total expenses: ",partner_total)

if My_total > partner_total: # Who spent more overall
    print("You spent more money overall.")
elif partner_total > My_total:
    print("Your partner spent more money overall.")
else:
    print("You both spent the same amount.")

biggest_difference = 0
biggest_category = ""

for category in My_expenses:
    difference = abs(My_expenses[category] - partners_expenses[category])
    if difference > biggest_difference:
        biggest_difference = difference
        biggest_category = category

print("Category with the biggest difference:", biggest_category)
print("Difference:", biggest_difference)

