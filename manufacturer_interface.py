from manufacturer_interface_functions import *


def manufacturer_interface():
    """ Code that runs when user selects Employee option. """

    continue_manufacturer_interface = True
    application_width = 120

    print()

    # Keeps asking for user command until they choose to exit.
    while continue_manufacturer_interface:

        continue_restock = True
        continue_add = True

        print("-" * application_width)
        print("Press 0 to check commands.")
        # Exception Handling Loop
        while True:
            try:
                user_command = int(input("> "))
                print("-" * application_width)
                print()
                break
            except ValueError:
                print("-" * application_width)
                print("Please enter an integer value.")

        if user_command == 0:
            print("Please enter corresponding index in order to run respective actions.")
            print("""1. Check Items in Stock
2. Restock Products
3. Add Products
4. Exit""")
        elif user_command == 1:
            display_product_details()
            print("-" * application_width)
            print()
        elif user_command == 2:
            while continue_restock:
                continue_restock = user_action_2()

        elif user_command == 3:
            while continue_add:
                user_action_3()
                continue_add = get_user_choice()

        elif user_command == 4:
            return True
        else:
            print("-" * application_width)
            print("The given index does not exists. Please select the correct index.")
            print("-" * application_width)
