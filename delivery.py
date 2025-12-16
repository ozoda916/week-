menu={
    "Burger": {"price": 10.0},
    "Pizza":  {"price": 15.0}
}
# Format: {ID: {"wallet": float, "status": str}}
customers = {
    "C1": {"wallet": 20.0, "status": "Regular"},
    "C2": {"wallet": 50.0, "status": "Gold"}    # Gets 10% off
}
orders = [
    ("C1", "Burger", 2),    # Valid. Cost: 20.0. Rem: 0.
    ("C2", "Pizza", 4),     # Valid. Cost: (60 * 0.9) = 54. Error: Insufficient balance (50 < 54).
    ("C3", "Salad", 1),     # Error: Customer not found.
    ("C1", "Soda", 1),      # Error: Item not on menu.
    ("C1", "Burger", 0)     # Error: Quantity must be positive integer.
]
def place_order(customers_db, menu_catalog, customer_id, item_name, quantity):
    if customer_id not in customers_db:
        raise KeyError("Customer not  Found")
    if item_name not in menu_catalog:
        raise KeyError("Item not on menu")  
    if  int(quantity) < 1:
        raise ValueError("Quantity must be positive integer")
    customer_status = customers_db[customer_id]["status"]
    item_price = menu_catalog[item_name]["price"]
    total_cost = quantity * item_price  
    if customer_status == "Gold":
        total_cost = total_cost*0.9
    customer_wallet = customers_db[customer_id]["wallet"]    
    if  customer_wallet < total_cost:
        raise ValueError ("Insufficient balance")    
    customer_wallet -= total_cost                                 
    return float(total_cost)

def run_delivery_batch(customers_db, menu_catalog, order_list):
    total_sales = 0.0
    failed_orders = 0
    for customer_id, item_name, quantity in order_list:
        try:
                total_cost = place_order(customers_db,menu_catalog, customer_id, item_name,quantity)
                total_sales = total_sales+total_cost
        except (KeyError, ValueError) as e:    
            print(f'Order Failed for{customer_id}:{e}')
            #print(f"Order Failed for [Customer]: [Message]")
            failed_orders = failed_orders + 1
            #return{'total_sales': float, 'failed_orders': int}
    return{"total_sales": float(total_sales), "failed_orders":failed_orders} 
result = run_delivery_batch(customers,menu, orders)
print(result)  