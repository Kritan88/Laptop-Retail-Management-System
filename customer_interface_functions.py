from datetime import datetime
from shared_functions import *


def update_quantity_customer(purchased_quantity: int, product_index: int) -> None:
    """ Takes product index and sold quantity and updates the quantity of corresponding item in file. """

    product_details = read_product_in_stock_file()

    product_details[product_index][3] = int(product_details[product_index][3]) - purchased_quantity

    with open('Product_Data/products_in_stock_details.txt', 'w') as file_object_2:
        for key, value in product_details.items():
            file_object_2.write(f"{value[0]}, {value[1]}, {value[2]}, "
                                f"{value[3]}, {value[4]}, {value[5]}\n")


def get_max_product_index() -> int:
    """ Returns the number of products in text file. """
    with open('Product_Data/products_in_stock_details.txt', 'r') as file_object:
        lines = file_object.readlines()

    return len(lines)


def get_product_quantity(index: int) -> int:
    """ Returns the quantity of product in given index. """

    product_details = read_product_in_stock_file()

    quantity = int(product_details.get(index)[3])

    return quantity


def get_details(index: int) -> tuple:
    """ Takes an index and returns a tuple containing all the details of the laptop corresponding to the index. """

    product_details = read_product_in_stock_file()

    product_info = (product_details.get(index)[0],
                    product_details.get(index)[1],
                    product_details.get(index)[2],
                    product_details.get(index)[3],
                    product_details.get(index)[4],
                    product_details.get(index)[5])

    return product_info


def display_customer_invoice_preview(purchased_products: dict, customer_name: str, customer_address: str, customer_contact: str,
                                     country: str) -> None:
    """ Takes product name, brand, price and customer name, address and print out an invoice preview. """

    now = datetime.now()
    date = now.date()
    time = now.strftime('%H:%M')
    gross_amount = 0
    if country == "NEPAL":
        shipping_cost = 0
    else:
        shipping_cost = 8

    # Bill Title/Heading
    shop_name = "Kamal Pokhari Laptop Store".upper()
    address = "Kamal Pokhari, Kathmandu".upper()
    sub_title = "Abbreviated Tax Invoice".upper()
    application_width = 76
    column_width = 15

    print()
    print("-" * application_width)
    print()
    print(f"{' ' * int((application_width / 2) - (len(shop_name) / 2))}{shop_name}")
    print(f"{' ' * int((application_width / 2) - (len(address) / 2))}{address}")
    print()
    print("-" * application_width)
    print(f"{' ' * int((application_width / 2) - (len(sub_title) / 2))}{sub_title}")
    print("-" * application_width)
    print()

    # Customer specific information Section
    print(f"Date: {date}")
    print(f"Time: {time}")
    print(f"Bill To: {customer_name}")
    print(f"Address: {customer_address}")
    print(f"Contact Info: {customer_contact}")
    print()

    # Details of purchased products
    print("-" * application_width)
    print("Particulars    Brand          Qty            Rate           Amount")
    print("-" * application_width)

    # Data is arranged in { index: [name, brand, price, purchased quantity] } format in purchased_product dictionary.
    for key, value in purchased_products.items():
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

    net_amount = gross_amount + shipping_cost
    print("-" * application_width)
    print(f"{' ' * 45}Gross Amount:  ${gross_amount}")
    print(f"{' ' * 45}Shipping Cost: ${shipping_cost}")
    print(f"{' ' * 45}Net Amount:    ${net_amount}")
    print()

    # Footnote
    print("-" * application_width)
    print("Thank You for enjoying great shopping experience.\n"
          "Goods exchange within 7 days with original bill.")
    print(f"Contact: 9801220615")
    print("-" * application_width)
    print()
    print()


def generate_customer_invoice(purchased_products: dict, customer_name: str, customer_address: str, customer_contact: str,
                              country: str) -> None:
    """ Takes product name, brand, price and customer name, address and generates an invoice. """

    now = datetime.now()
    date = now.date()
    time = now.strftime('%H:%M')
    file_name = f'Customer Invoice/{now.strftime("%d_%m_%Y")}_{customer_name.strip(" ")}.txt'
    gross_amount = 0

    if country == "NEPAL":
        shipping_cost = 0
    else:
        shipping_cost = 8

    # Bill Title/Heading
    shop_name = "Kamal Pokhari Laptop Store".upper()
    address = "Kamal Pokhari, Kathmandu".upper()
    sub_title = "Abbreviated Tax Invoice".upper()
    application_width = 76
    column_width = 15

    with open(file_name, 'w') as file_object:
        file_object.write("-" * application_width + "\n")
        file_object.write(f"{' ' * int((application_width / 2) - (len(shop_name) / 2))}{shop_name}\n")
        file_object.write(f"{' ' * int((application_width / 2) - (len(address) / 2))}{address}\n")
        file_object.write('\n')
        file_object.write("-" * application_width + "\n")
        file_object.write(f"{' ' * int((application_width / 2) - (len(sub_title) / 2))}{sub_title}\n")
        file_object.write("-" * application_width + "\n")
        file_object.write('\n')

        # Customer specific information Section
        file_object.write(f"Date: {date}\n")
        file_object.write(f"Time: {time}\n")
        file_object.write(f"Bill To: {customer_name}\n")
        file_object.write(f"Address: {customer_address}\n")
        file_object.write(f"Contact Info: {customer_contact}\n")
        file_object.write('\n')

        # Details of purchased products
        file_object.write("-" * application_width + "\n")
        file_object.write("Particulars    Brand          Qty            Rate           Amount\n")
        file_object.write("-" * application_width + "\n")

        # Data is arranged in { index: [name, brand, price, purchased quantity] } format in purchased_product dictionary.
        for key, value in purchased_products.items():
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

        net_amount = gross_amount + shipping_cost
        file_object.write("-" * application_width + "\n")
        file_object.write(f"{' ' * 45}Gross Amount:  ${gross_amount}\n")
        file_object.write(f"{' ' * 45}Shipping Cost: ${shipping_cost}\n")
        file_object.write(f"{' ' * 45}Net Amount:    ${net_amount}\n")
        file_object.write('\n')

        # Footnote
        file_object.write("-" * application_width + "\n")
        file_object.write(
            "Thank You for enjoying great shopping experience.\n"
            "Goods exchange within 7 days with original bill.\n")
        file_object.write(f"Contact: 9801220615\n")
        file_object.write("-" * application_width + "\n")
