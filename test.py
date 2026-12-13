"""name = input("Enter your name: ")
print("Hello", name)
age = float(input("Enter your age: "))
print("Next year you will be", age + 1)
"""
price = float(input("Enter price : "))
quantity = int(input("Enter quantity : "))
total = price * quantity
print("Total Price: ", total, "THB")
#:.3f ใช้กำหนดจุดทศนิยม
print(f"Total price : {total:.3f} THB")
product_name = input("Product_name : ")
product_price = float(input("Price : "))
product_quantity = int(input("Quantity : "))
total = product_price * product_quantity
print("========== RECEIPT ========")
print(f"Product Name : {product_name}")
print(f"Total : {total:.2f} THB.-")