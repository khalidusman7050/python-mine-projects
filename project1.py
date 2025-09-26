#Define the menue  of resturent

menu = {
    'pizza': 10.99,
    'burger': 8.99,
    'salad': 7.99,
    'soda': 1.99,
    'dessert': 5.49
}

#greet
print("Welcome to the Restaurant!")
print("pizza: $10.99\nburger: $8.99\nsalad: $7.99\nsoda: $1.99\ndessert: $5.49")

order_total = 0
item_1 = input("Enter the first item you want to order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print("your item{item_1} has been added to your order")
else:
    print("Sorry, we don't have that item {item_1}.")

another_item = input("Do you want to anthoer item? (yes/no): ")

if another_item == "yes":
    item_2 = input("Enter the second item you want to order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print("your item {item_2} has been added to your order")
    else:
        print("Sorry, we don't have that item {item_2}.")

print("the total amount  of items to pay is {order_total}")