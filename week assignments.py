# #Grocery store
# print("-----------Welcome to the Grocery Store!------------")
# customer_name = input("Enter your name: ")
# rice_price= int(input("Enter the price of rice: "))
# milk_price= int(input("Enter the price of milk: "))
# oil_price= int(input("Enter the price of oil: "))
# total_price = rice_price + milk_price + oil_price
# print("Total price for", customer_name, "is:", total_price)
# discount= int(input("Enter the discount percentage: "))
# gst= int(input("Enter the GST percentage: "))
# after_getting_discount = total_price - (total_price * discount / 100)
# adding_gst=(after_getting_discount * gst / 100)
# final_price = after_getting_discount + adding_gst
# print("final price for", customer_name, "is:", final_price)


 #resturent billing
print("===== WELCOME TO VARUN'S HOTEL =====")
print("=" * 36)
menu = [(1, "Pasta" , 100), (2, "Pizza" , 150), (3, "Burger" , 120), ]
for i in menu:
        item_id, item_name, item_price = i
        print(f"{item_id}   |  {item_name}   | Rs.{item_price}")
order = []
while True:
  user_item_id = int(input("Enter item ID to order(0 to finish): "))
  if user_item_id == 0:
    break
  item_quantity = int(input(f"Enter quantity for {menu[user_item_id - 1][1]}: "))
user_item_name = menu[user_item_id - 1][1]
sub_total = menu[user_item_id - 1][2] * item_quantity
order.append((user_item_name, item_quantity, sub_total))
grand_total = 0
print("===== FINAL BILL =====")
for item in order:
            user_item_name, item_quantity, subtotal = item
            print(f"{user_item_name}    x{item_quantity}  =  {subtotal}")
            grand_total+= subtotal
            print("Your total is :", sub_total)
            print("Adding GST of 5% :", sub_total * 5 / 100)
            adding_gst=(sub_total * 5 / 100)
            print("Your final bill is :", sub_total + adding_gst)
            break