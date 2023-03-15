class TrackOrders:
    def __init__(self):
        self.orders = []

    # aqui deve expor a quantidade de estoque
    def __len__(self):
        return len(self.orders)

    def add_new_order(self, customer, order, day):
        self.orders.append([customer, order, day])

    def get_most_ordered_dish_per_customer(self, customer):
        customer_orders = [
            order for order in self.orders if order[0] == customer]
        dishes_by_number_of_orders = dict()
        for order in customer_orders:
            if dishes_by_number_of_orders.get(order[1]):
                dishes_by_number_of_orders[order[1]] += 1
            else:
                dishes_by_number_of_orders[order[1]] = 1
        dish_amount = dishes_by_number_of_orders.items()
        most_ordered = ('dish', 0)
        for dish in dish_amount:
            if (dish[1]) > most_ordered[1]:
                most_ordered = dish
        return most_ordered[0]

    def get_never_ordered_per_customer(self, customer):
        all_dishes = set()
        for order in self.orders:
            if len(order[1]) > 1:
                all_dishes.add(order[1])
        customer_orders = [
            order for order in self.orders if order[0] == customer]
        dishes_ordered_by_joao = set()
        for order in customer_orders:
            dishes_ordered_by_joao.add(order[1])
        return all_dishes.difference(dishes_ordered_by_joao)

    def get_days_never_visited_per_customer(self, customer):
        all_days = set()
        for order in self.orders:
            if len(order[2]) > 1:
                all_days.add(order[2])
        customer_orders = [
            order for order in self.orders if order[0] == customer]
        days_visited_by_customer = set()
        for order in customer_orders:
            days_visited_by_customer.add(order[2])
        return all_days.difference(days_visited_by_customer)

    def get_busiest_day(self):
        days_by_number_of_orders = dict()
        for order in self.orders:
            if days_by_number_of_orders.get(order[2]):
                days_by_number_of_orders[order[2]] += 1
            else:
                days_by_number_of_orders[order[2]] = 1
        days_amount = days_by_number_of_orders.items()
        busiest_day = ('day', 0)
        for day in days_amount:
            if (day[1]) > busiest_day[1]:
                busiest_day = day
        return busiest_day[0]

    def get_least_busy_day(self):
        days_by_number_of_orders = dict()
        for order in self.orders:
            if days_by_number_of_orders.get(order[2]):
                days_by_number_of_orders[order[2]] += 1
            else:
                days_by_number_of_orders[order[2]] = 1
        days_amount = days_by_number_of_orders.items()
        busiest_day = ('day', 0)
        for day in days_amount:
            if (day[1]) < busiest_day[1] or busiest_day[0] == 'day':
                busiest_day = day
        return busiest_day[0]
