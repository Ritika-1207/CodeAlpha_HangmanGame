
stocks = {
    "TCS": 3500,
    "Infosys": 1500,
    "Wipro": 500,
    "Reliance": 2500
}
grand_total = 0
choice = "yes"
while choice == "yes":
    name = input("Enter stock name:")
    price = stocks[name]
    print("Stock price:", price)
    quantity = int(input("Enter quantity:"))
    total = price * quantity
    print("Total investment:", total)
    grand_total = grand_total + total
    choice = input("Add another stock? yes/no:")
print("Grand Total:", grand_total)
