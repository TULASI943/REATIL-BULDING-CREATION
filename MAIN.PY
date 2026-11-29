# Retail Billing with Multiple Discount Rules

print("===== RETAIL BILLING SYSTEM =====")

n = int(input("Enter number of products: "))

names = []
categories = []
prices = []
quantities = []
amounts = []
tax_rates = []

subtotal = 0

for i in range(n):

    print("\nEnter Product", i + 1)

    name = input("Enter product name: ")
    category = input("Enter category (Grocery/Electronics/Clothing/Other): ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    # Calculate product amount
    amount = price * quantity

    # Select category tax
    if category == "Grocery":
        tax = 5
    elif category == "Electronics":
        tax = 18
    elif category == "Clothing":
        tax = 12
    elif category == "Other":
        tax = 10
    else:
        print("Invalid category")
        continue

    names.append(name)
    categories.append(category)
    prices.append(price)
    quantities.append(quantity)
    amounts.append(amount)
    tax_rates.append(tax)

    subtotal = subtotal + amount


# Calculate threshold discount
if subtotal < 1000:
    discount_rate = 0
elif subtotal < 5000:
    discount_rate = 5
elif subtotal < 10000:
    discount_rate = 10
else:
    discount_rate = 15

discount = subtotal * discount_rate / 100

# Maximum concession limit
if discount > 1500:
    discount = 1500

total_tax = 0
final_total = 0

print("\n========== ITEMIZED INVOICE ==========")

print("Product\tCategory\tQuantity\tAmount")

for i in range(len(names)):

    # Allocate discount proportionally
    if subtotal > 0:
        item_discount = discount * amounts[i] / subtotal
    else:
        item_discount = 0

    taxable_amount = amounts[i] - item_discount

    item_tax = taxable_amount * tax_rates[i] / 100

    item_total = taxable_amount + item_tax

    total_tax = total_tax + item_tax
    final_total = final_total + item_total

    print("\n", names[i], "\t", categories[i],
          "\t", quantities[i], "\t", amounts[i])

    print("Discount:", item_discount)
    print("Tax:", item_tax)
    print("Item Total:", item_total)

print("\n========== BILL SUMMARY ==========")
print("Subtotal: Rs.", subtotal)
print("Discount Rate:", discount_rate, "%")
print("Total Discount: Rs.", discount)
print("Total Tax: Rs.", total_tax)
print("Final Bill Amount: Rs.", final_total)
print("==================================")
print("Thank you for shopping!")
