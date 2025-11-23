from customer_interface_functions import *


def customer_interface() -> bool:
    """ Code that runs when user selects Customer option. """
    continue_order = True
    application_width = 120
    print("-" * application_width)

    # Order Laptop Section
    print(f"{' ' * int((application_width / 2) - (len('Available Laptops') / 2))}{'Available Laptops'}")
    display_product_details()

    # Variables for bill/invoice generation
    cart = {}
    s_n = 1

    while continue_order:

        print("-" * application_width)
        print("Please provide the index corresponding to the laptop you want to order and its quantity. ")
        # Exception Handling Loop
        while True:
            try:
                index = int(input("Index: "))
                if index <= 0:
                    print("You can't enter negative value or Zero for Index.")
                    print("-" * application_width)
                else:
                    break
            except ValueError:
                print("Please enter an integer value in index.")
                print("-" * application_width)
        # Exception Handling Loop
        while True:
            try:
                quantity = int(input("Quantity: "))
                if quantity <= 0:
                    print("You can't enter negative value or Zero for quantity.")
                    print("-" * application_width)
                else:
                    break
            except ValueError:
                print("Please enter an integer value in quantity.")
                print("-" * application_width)
        print("-" * application_width)

        if index is None or quantity is None:
            print("Please fill up the necessary details properly.")
        elif index > get_max_product_index():
            print("The given index does not exists. Please select the correct index. ")
        elif quantity > get_product_quantity(index):
            print("We do not have enough units in stock. We deeply apologize for the inconvenience")
        else:
            # Bill section
            update_quantity_customer(quantity, index)
            pdt_name = get_details(index)[0]
            pdt_brand = get_details(index)[1]
            pdt_price = get_details(index)[2]

            # Data is arranged in { index: [name, brand, price, purchased quantity] } format in cart dictionary.
            cart.update({s_n: [pdt_name, pdt_brand, pdt_price, quantity]})
            s_n += 1

            continue_order = get_user_choice()

    print("-" * application_width)

    # User Credentials input Section
    print("Please enter your credentials in the following order. ")
    customer_name = input("Name: ")
    customer_address = input("Address : ")
    customer_contact = input("Contact Number: ")
    country = input("Country: ").upper()
    print("-" * application_width)

    # Print a preview of the bill text file that will be generated with closure of order.
    print()
    print("Bill Preview: ")
    display_customer_invoice_preview(cart, customer_name, customer_address, customer_contact, country)
    generate_customer_invoice(cart, customer_name, customer_address, customer_contact, country)
    print("-" * application_width)

    print("Congratulations on your purchase! \n"
          "Your order has been received and is now being processed. \n"
          "Thank you for choosing our laptop shop, \n"
          "and please don't hesitate to contact us if you have any questions or concerns. \n"
          "Would you like to return to Home Screen?(Y/N)")

    # Asks if user wants to continue to home screem or exit the program
    while True:
        will_continue = input("> ")
        print("-" * application_width)
        if will_continue.upper() == "NO" or will_continue.upper() == "N":
            return False
        elif will_continue.upper() == "YES" or will_continue.upper() == "Y":
            return True
        else:
            print("Please enter your choice as a Yes or No.")
