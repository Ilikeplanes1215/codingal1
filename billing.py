print("=== Grocery Billing Queue ===\n")

# --------- PART 1: the five counters ----------
low_price_items = 0
medium_price_items = 0
high_price_items = 0
customers_served = 0
total_sales = 0
billing = True

# --------- PART 2: the OUTER while loop ----------
while billing:
    customer_name = input("Enter customer's name: ")
    item_count = int(input(f"Hello {customer_name}, how many items are you buying? "))

    # --------- PART 3: continue on a bad item count ----------
    if item_count <= 0:
        print("Invalid Item count. Please enter a positive number.\n")
        continue

    # --------- PART 4: the INNER while loop ----------
    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Enter item name: ")
        price = int(input(f"What is the price of the {item_name}? "))
        quantity = int(input(f"How much {item_name}s are you buying? "))

        # --------- PART 5: item total and price band ----------
        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity. Please enter again\n")
            continue

        item_total = price * quantity
        print(f"{item_name}: {quantity} x {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        elif price > 100:
            high_price_items += quantity

        item_number += 1

    # --------- PART 6: finish the customer, ask about the next ----------
    customers_served += 1
    total_sales += customer_total
    print(f"\nTotal for {customer_name}: {customer_total}")
    print("Billing complete!")

    again = input("Next customer? (yes/no): ").lower()
    if again != "yes":
        billing = False

# --------- PART 7: the NESTED for report ----------
print("\n=== Grocery Category Report ===")
for slot in range(1, 4):
    if slot == 1:
        label, total = "Low price items", low_price_items
    elif slot == 2:
        label, total = "Medium price items", medium_price_items
    elif slot == 3:
        label, total = "High price items", high_price_items
    print(f"{label}: {total} ", end="")
    for item in range(total):
            print("*", end="")
            print()