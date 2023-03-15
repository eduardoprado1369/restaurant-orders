def get_orders_by_person(orders, person):
    return [order for order in orders if order[0] == person]
