def normalize(carts):
    rows = []
    for cart in carts:
        for product in cart["products"]:
            quantity = int(product["quantity"])
            price = float(product["price"])
            if quantity <= 0 or price < 0:
                raise ValueError("Invalid order line")
            rows.append((cart["id"], product["id"], quantity, price))
    return rows
