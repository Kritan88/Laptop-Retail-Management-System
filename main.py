from customer_interface import customer_interface
from manufacturer_interface import manufacturer_interface

run_program = True

# Title / Heading of the application
title_address = "Kamal Pokhari, Kathmandu"
title = "Kamal Pokhari Laptop Store"
greeting = "Welcome to our laptop shop! Find your perfect machine for work or leisure."
application_width = 120

print()
print()
print(f"{' ' * int((application_width/2) - (len(title) / 2))}{title}")
print(f"{' '* int((application_width/2)-(len(title_address)/2))}{title_address}")
print()
print("-" * application_width)
print(f"{' '* int((application_width/2)-(len(greeting)/2))}{greeting}")
print("-" * application_width)
print()

while run_program:
    print("""How would you like to use this platform?
1. Sell to Customer
2. Restock from Manufacturer
3. Exit""")
    user_input = input("> ")
    if user_input == "1" or user_input.upper() == "CUSTOMER":
        run_program = customer_interface()
    elif user_input == "2" or user_input.upper() == "MANUFACTURER":
        run_program = manufacturer_interface()
    elif user_input == "3" or user_input.upper() == "EXIT":
        run_program = False
    else:
        print("Please enter the index or value of given options.")
        print("-" * application_width)
