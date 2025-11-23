def read_product_in_stock_file() -> dict:
    """ Reads and stores the data in a dictionary. """
    with open('Product_Data/products_in_stock_details.txt', 'r') as file_object:
        lines = file_object.readlines()

    product_details = {}
    laptop_id = 1

    # Splits the lines and stores in the dictionary after necessary formatting
    for line in lines:
        line = line.rstrip()
        product_details.update({laptop_id: line.split(', ')})
        laptop_id += 1

    # Removing the last element of the dictionary
    # in case a new empty line is present in the file.
    if product_details.get(-1) == "":
        product_details.pop(-1)

    return product_details


def read_manufacturer_products_file() -> dict:
    """ Reads and store data of manufacturer products in a dictionary. """
    with open('Product_Data/manufacturer_products.txt', 'r') as file_object:
        lines = file_object.readlines()

    product_details = {}

    # Splits the lines and stores in the dictionary after necessary formatting
    for line in lines:
        line = line.rstrip()
        line = line.split(': ')
        manufacturer_products_string = line[1].split('; ')
        manufacturer_products = []

        for each in manufacturer_products_string:
            manufacturer_products.append(each.split(', '))

        product_details.update({line[0]: manufacturer_products})

    return product_details


def extract_product_details(index: int) -> dict:
    """ Takes the index of manufacturer and returns a dict containing details of all the products. """

    product_details = read_manufacturer_products_file()

    each_product = {}
    product_id = 1

    for each in product_details.get(str(index)):
        each_product.update({product_id: each})
        product_id += 1

    return each_product


def display_product_details() -> None:
    """ Displays all the details of products in stock in suitably annotated form. """

    product_details = read_product_in_stock_file()
    column_width = 16
    application_width = 120

    # Removing the last element of the dictionary in case a new empty line is present in the file.
    if product_details.get(-1) == "":
        product_details.pop(-1)

    # Table Heading
    print("-" * application_width)
    print(
        f"S.N             NAME            BRAND           PRICE           QUANTITY        PROCESSOR       GRAPHICS CARD")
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
            f"{value[4] + ' ' * int(column_width - len(str(value[4])))}"
            f"{value[5] + ' ' * int(column_width - len(str(value[5])))}")


def get_user_choice() -> bool:
    """ Asks the user if they want to continue or not and returns boolean representing user's choice. """

    application_width = 120

    while True:
        print("Would you like to continue?(Y/N) ")
        customer_input = input("> ")
        print("-" * application_width)
        print()
        if customer_input.upper() == "N" or customer_input.upper() == "NO":
            return False
        elif customer_input.upper() == "Y" or customer_input.upper() == "YES":
            return True
        else:
            print("-" * application_width)
            print("Please enter your choice as a Yes or No.")
            print("-" * application_width)
            print()
