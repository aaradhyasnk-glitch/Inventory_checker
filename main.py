items = ["pencil","eraser","notebook" ]
stock_count = [12, 6 , 9]
inventory = {item : count for  item,count in zip (items,stock_count) } 
print (inventory)

in_stock_items = [item for item in items if inventory[item] > 0 ]

print ("in_stock_items", in_stock_items)

chosen_item = input ("Which item do you want to buy? :")

if chosen_item not in inventory or inventory [chosen_item] == 0 : 
    print (chosen_item , "OUT OF STOCK!!")
    exit()

prices = [ 10 , 3 , 5]
markup = int (input ("Enter the markup amount to add to every price : "))

marked_up_prices = list (map(lambda a : a + markup, prices))
print ("Marked Up prices : ", marked_up_prices)

item_index = items.index (chosen_item)

chosen_price = marked_up_prices[item_index]
print ("Price of ", chosen_item, "after markup : ",chosen_price)

inventory [chosen_item] = inventory [chosen_item] - 1 
print (chosen_item, "purchased!! Remaining stock : ", inventory [ chosen_item])