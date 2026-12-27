product = input("Enter product name: ")
unitprice=float(input("Enter Price: "))
quantity=int(input("Enter Quantity: "))
discount=float(input("Enter discount: "))

subtotal=(unitprice*quantity)

discount_amount=(subtotal*discount)/100
total_amount=(subtotal-discount_amount)
print("------Stationary Bill------")
print(f"Product name: {product}")
print(f"Quantity: {quantity}")
print(f"Subtotal amount: {subtotal}")
print("-------Total Bill----------")
print(f"Discount amount: {discount_amount}")
print(f"Dicounted Amount : subtotalamount{subtotal}-dicounted amount{discount_amount}")
print(f"Your Total bill After Dicount: {total_amount}")
