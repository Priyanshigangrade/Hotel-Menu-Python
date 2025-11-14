#Defin the menu of restaurant
menu = {
    'Pizza': 100,
    'Pasta': '80',
    'Mac Burger': 60,
    'Coke': 20,
    'Salad': 50,
    'Ice Cream': 40,
    'Cake': 300
}
#Greet 
print("Welcome to our Restaurant!")
print(" Pizza: 100\n Pasta: 80\n Mac Burger: 60\n Coke: 20 \n Salad: 50\n Ice Cream: 40 \nCake: 300")

order_total=0
item_1 = input("Enter the item you want to order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} has been added to your order. Your total is now {order_total}.")
else:
    print(f"Sorry, we don't have {item_1} on the menu.")    

another_item = input("Do you want to order another item? (yes/no): ")
if another_item.lower() == 'yes':
    item_2 = input("Enter the item you want to order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} has been added to your order. Your total is now {order_total}.")
    else:
        print(f"Sorry, we don't have {item_2} on the menu.")
print(f"Your final order total is {order_total}. Thank you for dining with us!")
