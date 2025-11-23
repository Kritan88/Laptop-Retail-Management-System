from _datetime import datetime
from shared_functions import *
from customer_interface_functions import get_max_product_index


def get_max_manufacturer_index() -> int:
    """ Returns the number of manufacturers in the file. """

    product_details = read_manufacturer_products_file()

    return len(product_details)


def get_manufacturer_name(manufacturer_index: int) -> str:
    """ Takes manufacturer index and returns the name of the manufacturer. """

    if manufacturer_index == 1:
        return 'Razer'
    elif manufacturer_index == 2:
        return 'Dell'
    elif manufacturer_index == 3:
        return 'Alienware'
    elif manufacturer_index == 4:
        return 'Acer'
    else:
        return 'Apple'


def get_max_manufacturer_products(manufacturer_index: int) -> int:
    """ Takes the manufacturers index and returns the number of products available. """

    product_details = extract_product_details(manufacturer_index)

    return len(product_details)


def get_manufacturer_product_details(manufacturer_index: int, product_index: int) -> list:
    """ Takes manufacturer index and product index and returns a list containing all details of the product. """

    all_product_details = extract_product_details(manufacturer_index)
    product_detail = all_product_details.get(product_index)

    return product_detail


def display_manufacturer_products(index: int) -> None:
    """ Takes an index and displays all the products being sold by the respective manufacturer. """

    product_details = extract_product_details(index)

    column_width = 16
    application_width = 120

    print("-" * application_width)
    print(
        f"S.N             NAME            BRAND           PRICE           PROCESSOR       GRAPHICS CARD")
    print("-" * application_width)

    # Subtracting the cell argument length from the column width
    # and adding the corresponding number of " "/spaces to align the columns
    for key, value in product_details.items():
        print(
            f"{str(key) + ' ' * int(column_width - len(str(key)))}"
            f"{value[0] + ' ' * int(column_width - len(str(value[0])))}"
            f"{value[1] + ' ' * int(column_width - len(str(value[1])))}"
            f"{value[2] + ' ' * int(column_width - len(str(value[2])))}"
            f"{value[3] + ' ' * int(column_width - len(str(value[3])))}"
            f"{value[4] + ' ' * int(column_width - len(str(value[4])))}")
    print("-" * application_width)
    print()


def is_present(manufacturer_index: int, product_index: int) -> bool:
    """ Takes manufacturer index and product_index and returns if the product is present in product_in_stock_details file. """

    present = False

    manufacturer_products = extract_product_details(manufacturer_index)
    products_in_stock = read_product_in_stock_file()

    for value in products_in_stock.values():
        if manufacturer_products.get(product_index)[0] == value[0] \
                and manufacturer_products.get(product_index)[1] == value[1] \
                and manufacturer_products.get(product_index)[2] == value[2] \
                and manufacturer_products.get(product_index)[3] == value[4] \
                and manufacturer_products.get(product_index)[4] == value[5]:
            present = True
            break
        else:
            present = False

    return present


def update_quantity_restock(purchased_quantity: int, name: str, brand: str, price: str) -> None:
    """ Takes name, brand and price and updates the quantity of given product. """

    product_details = read_product_in_stock_file()

    # Checks for the product with same name, brand and price and updates its quantity
    for key, value in product_details.items():
        if value[0] == name and value[1] == brand and value[2] == price:
            product_details.get(key)[3] = int(product_details.get(key)[3]) + purchased_quantity

    with open('Product_Data/products_in_stock_details.txt', 'w') as file_object_2:
        for key, value in product_details.items():
            file_object_2.write(f"{value[0]}, {value[1]}, {value[2]}, "
                                f"{value[3]}, {value[4]}, {value[5]}\n")


def add_item(name: str, brand: str, price: str, processor: str, graphics: str) -> None:
    """ Takes all the necessary attributes of the item and adds it to the file. """

    product_details = read_product_in_stock_file()
    laptop_id = get_max_product_index() + 1
    new_item = [name, brand, price, "0", processor, graphics]

    product_details.update({laptop_id: new_item})

    with open('Product_Data/products_in_stock_details.txt', 'w') as file_object_2:
        for key, value in product_details.items():
            file_object_2.write(f"{value[0]}, {value[1]}, {value[2]}, "
                                f"{value[3]}, {value[4]}, {value[5]}\n")


def user_action_2() -> bool:
    """ Code that runs when employee wants to restock and item"""
    application_width = 120
    continue_order = True

    # Variables for bill/invoice generation
    cart = {}
    s_n = 1

    print("Available Manufacturers:")
    print("""1. Razer
2. Dell
3. Alienware
4. Acer
5. Apple
6. Exit""")
    print()
    print(
        "Please provide the index corresponding to the manufacturer that you want to source products from.")
    # Exception Handling Loop
    while True:
        try:
            manufacturer = int(input("> "))
            print("-" * application_width)
            print()
            break
        except ValueError:
            print("-" * application_width)
            print("Please enter an integer value.")
            print("-" * application_width)

    # Bookmark
    if manufacturer in (1, 2, 3, 4, 5, 6):
        while continue_order:

            if manufacturer == 1:
                display_manufacturer_products(1)
            elif manufacturer == 2:
                display_manufacturer_products(2)
            elif manufacturer == 3:
                display_manufacturer_products(3)
            elif manufacturer == 4:
                display_manufacturer_products(4)
            elif manufacturer == 5:
                display_manufacturer_products(5)
            elif manufacturer == 6:
                return False

            print()
            print("-" * application_width)

            print(
                "Please provide the index corresponding to the laptop you want to order and its quantity. ")

            # Exception Handling Loop
            while True:
                try:
                    index = int(input("Index: "))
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
                print("-" * application_width)
                print()
            elif index > get_max_manufacturer_products(manufacturer) or index <= 0:
                print("The given index does not exists. Please select the correct index. ")
                print("-" * application_width)
                print()
            elif not is_present(manufacturer, index):
                print("You have yet to add the corresponding product to stock.\n"
                      "Please add the item to stock file before sourcing the product.")
                print("-" * application_width)
                print()
                user_action_3()
            else:
                name = get_manufacturer_product_details(manufacturer, index)[0]
                brand = get_manufacturer_product_details(manufacturer, index)[1]
                price = get_manufacturer_product_details(manufacturer, index)[2]
                update_quantity_restock(quantity, name, brand, price)

                print()

                # Data is arranged in { index: [name, brand, price, purchased quantity] } format in cart dictionary.
                cart.update({s_n: [name, brand, price, quantity]})
                s_n += 1

                continue_order = get_user_choice()

        # Bill Preview
        print("Bill Preview:")
        display_manufacturer_invoice_preview(manufacturer, cart)
        generate_manufacturer_invoice(manufacturer, cart)

    else:
        print("-" * application_width)
        print("The given index does not exists. Please select the correct index. ")
        print("-" * application_width)
        print()


def user_action_3():
    """ Code that runs when employee wants to add a product in file. """

    application_width = 120

    print("Please fill up the following details.")
    name = input("Name: ")
    brand = input("Brand: ")
    # Exception Handling Loop
    while True:
        try:
            price = int(input("Price: ").strip("$"))
            if price <= 0:
                print("You can't enter negative value or Zero for quantity.")
                print("-" * application_width)
            else:
                price = "$" + str(price)
                break
        except ValueError:
            print("Please enter an integer value in price.")
            print("-" * application_width)
    processor = input("Processor: ")
    graphics_card = input("Graphics Card: ")
    add_item(name, brand, price, processor, graphics_card)
    print()
    print("-" * 120)
    print()


def display_manufacturer_invoice_preview(manufacturer_index: int, purchased_products: dict) -> None:
    """ Takes manufacturer index and product index and generates an invoice preview. """

    now = datetime.now()
    date = now.date()
    time = now.strftime('%H:%M')

    # Bill Title/Heading
    manufacturer_name = get_manufacturer_name(manufacturer_index).upper() + " COMPANY"
    sub_title = "Abbreviated Tax Invoice".upper()
    gross_amount = 0
    application_width = 76
    column_width = 15

    print()
    print("-" * application_width)
    print()
    print(f"{' ' * int((application_width / 2) - (len(manufacturer_name) / 2))}{manufacturer_name}")
    print()
    print("-" * application_width)
    print(f"{' ' * int((application_width / 2) - (len(sub_title) / 2))}{sub_title}")
    print("-" * application_width)
    print()

    # Customer specific information Section
    print(f"Date: {date}")
    print(f"Time: {time}")
    print(f"Bill To: Kamal Pokhari Laptop Store")
    print(f"Address: Kamal Pokhari, Kathmandu")
    print(f"Contact Info: 9801220615")
    print()

    # Details of purchased products
    print("-" * application_width)
    print("Particulars    Brand          Qty            Rate           Amount")
    print("-" * application_width)

    for value in purchased_products.values():
        amount = int(value[2].strip('$')) * int(value[3])

        # Subtracting the cell argument length from the column width
        # and adding the corresponding number of " "/spaces to align the columns
        print(
            f"{str(value[0]) + ' ' * int(column_width - len(str(value[0])))}"
            f"{str(value[1]) + ' ' * int(column_width - len(str(value[1])))}"
            f"{str(value[3]) + ' ' * int(column_width - len(str(value[3])))}"
            f"{str(value[2]) + ' ' * int(column_width - len(str(value[2])))}"
            f"${amount}")
        gross_amount += amount

    tax = gross_amount * 13/100
    net_amount = gross_amount + tax

    print("-" * application_width)
    print(f"{' ' * 45}Gross Amount:  ${gross_amount}")
    print(f"{' ' * 45}Tax:           ${tax}")
    print(f"{' ' * 45}Net Amount:    ${net_amount}")
    print()

    # Footnote
    print("-" * application_width)
    print("Thank You for your patronage.\nGoods exchange with credit must be paid within 25 days of original invoice \ngeneration.\n")
    print(f"Contact: 9841658879")
    print("-" * application_width)
    print()
    print()


def generate_manufacturer_invoice(manufacturer_index: int, purchased_products: dict) -> None:
    """ Takes manufacturer index and product index and generates an invoice. """

    now = datetime.now()
    date = now.date()
    time = now.strftime('%H:%M')
    file_name = f'Manufacturer Invoice/{now.strftime("%d_%m_%Y_%H_%M_%S")}_{get_manufacturer_name(manufacturer_index)}.txt'

    # Bill Title/Heading
    manufacturer_name = get_manufacturer_name(manufacturer_index).upper() + " COMPANY"
    sub_title = "Abbreviated Tax Invoice".upper()
    gross_amount = 0
    application_width = 76
    column_width = 15

    with open(file_name, 'w') as file_object:
        file_object.write("\n")
        file_object.write("-" * application_width + "\n")
        file_object.write("\n")
        file_object.write(f"{' ' * int((application_width / 2) - (len(manufacturer_name) / 2))}{manufacturer_name}\n")
        file_object.write("\n")
        file_object.write("-" * application_width + "\n")
        file_object.write(f"{' ' * int((application_width / 2) - (len(sub_title) / 2))}{sub_title}\n")
        file_object.write("-" * application_width + "\n")
        file_object.write("\n")

        # Customer specific information Section
        file_object.write(f"Date: {date}\n")
        file_object.write(f"Time: {time}\n")
        file_object.write(f"Bill To: Kamal Pokhari Laptop Store\n")
        file_object.write(f"Address: Kamal Pokhari, Kathmandu\n")
        file_object.write(f"Contact Info: 9801220615\n")
        file_object.write("\n")

        # Details of purchased products
        file_object.write("-" * application_width + "\n")
        file_object.write("Particulars    Brand          Qty            Rate           Amount\n")
        file_object.write("-" * application_width + "\n")

        for value in purchased_products.values():
            amount = int(value[2].strip('$')) * int(value[3])

            # Subtracting the cell argument length from the column width
            # and adding the corresponding number of " "/spaces to align the columns
            file_object.write(
                f"{str(value[0]) + ' ' * int(column_width - len(str(value[0])))}"
                f"{str(value[1]) + ' ' * int(column_width - len(str(value[1])))}"
                f"{str(value[3]) + ' ' * int(column_width - len(str(value[3])))}"
                f"{str(value[2]) + ' ' * int(column_width - len(str(value[2])))}"
                f"${amount}\n")
            gross_amount += amount

        tax = gross_amount * 13 / 100
        net_amount = gross_amount + tax

        file_object.write("-" * application_width + "\n")
        file_object.write(f"{' ' * 45}Gross Amount:  ${gross_amount}\n")
        file_object.write(f"{' ' * 45}Tax:           ${tax}\n")
        file_object.write(f"{' ' * 45}Net Amount:    ${net_amount}\n")
        file_object.write("\n")

        # Footnote
        file_object.write("-" * application_width + "\n")
        file_object.write(
            "Thank You for your patronage.\nGoods exchange with credit must be paid within 25 days of original invoice \ngeneration.\n")
        file_object.write(f"Contact: 9841658879\n")
        file_object.write("-" * application_width + "\n")
        file_object.write("\n")
        file_object.write("\n")
