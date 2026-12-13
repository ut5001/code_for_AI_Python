price = input("Enter product price: ")
quantity = 3
total = price * quantity
final_price = total + 50
print("Total price:", final_price)
# TypeError

""""
fruits = ["Apple", "Banana", "Orange"]
for i in range(4):
    print(fruits[i])
"""
"""
products = {
    "apple": 20,
    "banana": 15,
    "orange": 25
}
product_name = input("Enter product name: ")
price = products[product_name]
print("Price:", price, "baht")
#KeyError
#ให้ลองกรอกสินค้าที่ไม่มีในลิสต์ mango มันควรจะต้องโชว์ Product not found.
"""
"""
scores = [80, 70, 90]
average = sum(scores) / 2
print("Average:", average)
"""