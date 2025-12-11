menu={
    'pizza':200,
    'pasta':200,
    'burger':180,
    'saladd':100,
    'water':20,


}
print("welcome to shuvams cafe")
print( "\n pizza:20 \n pasta:30 \n salad:30")
order_total = 0

item1=input("what do you want to order:")
if item1 in menu:
    order_total=order_total+menu[item1]
    print(f"your order{item1} has been taken under consideration")

else:
    print("please enter something elsewhich is in the menu")


anotherorder=input("do you want to order anything else:(yes or no)")
if anotherorder =="yes":
    item_2=input("enter second item=")
    if item_2 in menu:
        order_total=order_total+ menu[item_2]
    else:
     print("please enter something elsewhich is in the menu")



print(f"u have ordered \n {item1} \n {item_2} ")
print("total  price=",order_total)