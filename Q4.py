food_order = {'Pizza': 2, 'Burger': 1, 'Fries': 3}

print("Food Items : ",food_order.keys())
print("Quantity : ",food_order.values())
print()
for i in food_order:
    print(i,"is having",food_order[i],"quantity in given dictionary")