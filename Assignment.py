stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}


def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, tea, amount):
    left = stock[tea]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[tea] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'tea: amount'")
    tea = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, tea, amount)
    sale_record = (tea, amount)
    return sale_record


stock = stock.copy()
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, sale)
        tea, amount = sale_record
        sold[tea] = sold.get(tea, 0) + amount
        accepted = accepted + 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected = rejected + 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected = rejected + 1
        print(f"{sale} -> unknown tea {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for tea, amount in sold.items():
        print(f"  {tea}: {amount}")

    best_tea = ""
    best_amount = 0
    for tea, amount in sold.items():
        if amount > best_amount:
            best_amount = amount
            best_tea = tea
    print(f"Best seller: {best_tea} ({best_amount} boxes)")

out = []
for tea, left in stock.items():
    if left == 0:
        out.append(tea)

if len(out) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out)}")