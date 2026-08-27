from database import stock
from functions import *

print("ALL PRODUCTS")
showMyStock(stock)

addProduct(stock, "Keyboard", 45)
showMyStock(stock)

removeProduct(stock, 1)
showMyStock(stock)