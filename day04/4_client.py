# Task 4: Clients using Tuples

clients = [
    ("Rahul", "Ahmedabad", 5000),
    ("Priya", "Surat", 6000),
    ("Amit", "Rajkot", 4000),
    ("Neha", "Vadodara", 7000),
    ("Ravi", "Bhavnagar", 3000)
]

total_revenue = 0

for name, city, monthly_fee in clients:
    print("Name:", name)
    print("City:", city)
    print("Monthly Fee:", monthly_fee)
    print("----------------")

    total_revenue = total_revenue + monthly_fee

print("Total Monthly Revenue:", total_revenue)