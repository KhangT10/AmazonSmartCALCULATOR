def get_number(prompt):

    while True:

        text = input(prompt + ": ")
        text = text.replace("$", "")
        text = text.replace(",", "")
        text = text.replace("%", "")

        try:
            number = float(text)
        except ValueError:
            print("Please enter a number")
            continue

        if number < 0:
            print("Please enter a number that is 0 or more")
        else:
            return number


# Function to Calculate Profit

def calculate_profit(selling_price, product_cost, referral_percent, fba_fee, shipping_cost, prep_cost):

    # Calculate Amazon Fees

    referral_fee_amount = (selling_price * referral_percent) / 100

    # Calculate Total Expenses

    total_expenses = product_cost + referral_fee_amount + fba_fee + shipping_cost + prep_cost

    # Calculate Net Profit

    profit = selling_price - total_expenses

    # Calculate ROI

    investment = product_cost + shipping_cost + prep_cost

    if investment > 0:
        roi = (profit / investment) * 100
    else:
        roi = 0

    # Calculate Profit Margin

    if selling_price > 0:
        margin = (profit / selling_price) * 100
    else:
        margin = 0

    return total_expenses, profit, roi, margin


# Function to Save a Product

def save_product(product_name, profit, roi, status):

    answer = input("Save this product? (y/n): ")

    if answer == "y" or answer == "Y":

        product_name = product_name.replace(",", " ")

        file = open("saved_products.txt", "a")
        file.write(product_name + "," + format(profit, ".2f") + "," + format(roi, ".2f") + "," + status + "\n")
        file.close()

        print("Product Saved")


# Function for Single Product Calculator

def single_product_calculator():

    print()
    print("Amazon Price Calculator")

    # Product Information

    product_name = input("Enter Product Name: ")

    selling_price = get_number("Enter Selling Price")
    product_cost = get_number("Enter Product Cost")
    referral_percent = get_number("Enter Referral Fee Percentage")
    fba_fee = get_number("Enter FBA Fulfillment Fee")
    shipping_cost = get_number("Enter Shipping Cost")
    prep_cost = get_number("Enter Prep Cost")

    # Calculate Results

    total_expenses, profit, roi, margin = calculate_profit(selling_price, product_cost, referral_percent, fba_fee, shipping_cost, prep_cost)

    # Decide if the Product is Profitable

    if profit >= 5:
        status = "GREAT PRODUCT"
    elif profit > 0:
        status = "PROFITABLE"
    else:
        status = "NOT PROFITABLE"

    # Calculate Break Even Price

    other_costs = product_cost + fba_fee + shipping_cost + prep_cost

    if referral_percent < 100:
        break_even = other_costs / (1 - referral_percent / 100)
    else:
        break_even = 0

    # Display Results

    print()
    print("Profit Results")

    print("Product Name:", product_name)
    print("Selling Price: $" + format(selling_price, ".2f"))
    print("Total Expenses: $" + format(total_expenses, ".2f"))
    print("Net Profit: $" + format(profit, ".2f"))
    print("ROI: " + format(roi, ".2f") + "%")
    print("Profit Margin: " + format(margin, ".2f") + "%")
    print("Break Even Price: $" + format(break_even, ".2f"))
    print("Status:", status)

    print()
    save_product(product_name, profit, roi, status)


# Function for Bulk Purchase Calculator

def bulk_purchase_calculator():

    print()
    print("Bulk Purchase Calculator")

    # Product Information

    product_name = input("Enter Product Name: ")
    quantity = int(get_number("Enter Number of Units"))

    if quantity <= 0:
        print("Please enter a quantity greater than zero")
        return

    selling_price = get_number("Enter Selling Price Per Unit")
    product_cost = get_number("Enter Product Cost Per Unit")
    referral_percent = get_number("Enter Referral Fee Percentage")
    fba_fee = get_number("Enter FBA Fulfillment Fee Per Unit")
    shipping_cost = get_number("Enter Total Shipping Cost")
    prep_cost = get_number("Enter Prep Cost Per Unit")

    # Shipping is a total so split it between the units

    shipping_per_unit = shipping_cost / quantity

    # Calculate Results Per Unit

    unit_expenses, unit_profit, roi, margin = calculate_profit(selling_price, product_cost, referral_percent, fba_fee, shipping_per_unit, prep_cost)

    # Calculate Totals

    total_revenue = selling_price * quantity
    total_expenses = unit_expenses * quantity
    total_profit = unit_profit * quantity

    # Decide if the Purchase is Profitable

    if total_profit >= 50:
        status = "GREAT BULK PURCHASE"
    elif total_profit > 0:
        status = "PROFITABLE"
    else:
        status = "NOT PROFITABLE"

    # Display Results

    print()
    print("Bulk Purchase Results")

    print("Product Name:", product_name)
    print("Units Purchased:", quantity)
    print("Total Revenue: $" + format(total_revenue, ".2f"))
    print("Total Expenses: $" + format(total_expenses, ".2f"))
    print("Total Profit: $" + format(total_profit, ".2f"))
    print("Profit Per Unit: $" + format(unit_profit, ".2f"))
    print("ROI: " + format(roi, ".2f") + "%")
    print("Profit Margin: " + format(margin, ".2f") + "%")
    print("Status:", status)

    print()
    save_product(product_name + " x" + str(quantity), total_profit, roi, status)


# Function for Product Comparison

def compare_products():

    print()
    print("Product Comparison")

    names = []
    profits = []
    rois = []

    # Ask for Both Products

    for number in range(1, 3):

        print()
        print("Product", number)

        name = input("Enter Product Name: ")
        selling_price = get_number("Enter Selling Price")
        product_cost = get_number("Enter Product Cost")
        referral_percent = get_number("Enter Referral Fee Percentage")
        fba_fee = get_number("Enter FBA Fee")
        shipping_cost = get_number("Enter Shipping Cost")
        prep_cost = get_number("Enter Prep Cost")

        total_expenses, profit, roi, margin = calculate_profit(selling_price, product_cost, referral_percent, fba_fee, shipping_cost, prep_cost)

        names.append(name)
        profits.append(profit)
        rois.append(roi)

    # Display Comparison Results

    print()
    print("Product Comparison Results")

    print(names[0], "Profit: $" + format(profits[0], ".2f"))
    print(names[0], "ROI: " + format(rois[0], ".2f") + "%")

    print(names[1], "Profit: $" + format(profits[1], ".2f"))
    print(names[1], "ROI: " + format(rois[1], ".2f") + "%")

    print()

    # Compare Profit

    if profits[0] > profits[1]:
        print(names[0], "has higher profit")
    elif profits[1] > profits[0]:
        print(names[1], "has higher profit")
    else:
        print("Both products have equal profit")

    # Compare ROI

    if rois[0] > rois[1]:
        print(names[0], "has higher ROI")
    elif rois[1] > rois[0]:
        print(names[1], "has higher ROI")
    else:
        print("Both products have equal ROI")


# Function to View Saved Products

def view_saved_products():

    print()
    print("Saved Products")

    try:
        file = open("saved_products.txt", "r")
    except FileNotFoundError:
        print("No saved products yet")
        return

    total_profit = 0
    count = 0

    for line in file:

        parts = line.strip().split(",")

        if len(parts) == 4:
            print(parts[0], "| Profit: $" + parts[1], "| ROI: " + parts[2] + "%", "|", parts[3])
            total_profit = total_profit + float(parts[1])
            count = count + 1

    file.close()

    print()
    print("Number of Saved Products:", count)
    print("Total Profit: $" + format(total_profit, ".2f"))


#Main Menu

def main_menu():

    choice = ""

    while choice != "5":

        print()
        print("Amazon Smart Calculator")
        print("1. Single Product Calculator")
        print("2. Bulk Purchase Calculator")
        print("3. Product Comparison")
        print("4. View Saved Products")
        print("5. Exit")

        choice = input("Select an Option: ")

        if choice == "1":
            single_product_calculator()

        elif choice == "2":
            bulk_purchase_calculator()

        elif choice == "3":
            compare_products()

        elif choice == "4":
            view_saved_products()

        elif choice == "5":
            print("Thank you for using Amazon Smart Calculator")

        else:
            print("Invalid Option. Please Try Again")

#Start Program

main_menu()
