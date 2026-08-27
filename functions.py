def showMyStock(stock):
    for product in stock["products"]:
        print(f"ID: {product[0]}\nName: {product[1]}\nPrice: {product[2]}\n")


def addProduct(stock, name, price):
    new_id = len(stock["products"]) + 1
    new_product = [new_id, name, price]
    stock["products"].append(new_product)

    print(f"'{name}' adlı məhsul (ID: {new_id}) uğurla əlavə olundu.")


def removeProduct(stock, product_id):
    for product in stock["products"]:
        if product[0] == product_id:
            stock["products"].remove(product)
            print(f"ID: {product_id} olan məhsul silindi.")
            return

    print(f"ID: {product_id} olan məhsul tapılmadı.")