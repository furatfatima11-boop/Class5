actual_cost =float(input("Please enter actual product price:"))
sale_cost = float(input("Please enter the sale cost:"))
if sale_cost > actual_cost: 
    amount = sale_cost - actual_cost
    print("Total profit = {0}".format(amount))
else:
    amount = actual_cost - sale_cost
    print("Total lose = {0}".format(amount))