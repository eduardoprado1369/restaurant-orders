class InventoryControl:
    def __init__(self):
        self.INGREDIENTS = {
            'hamburguer': ['pao', 'carne', 'queijo'],
            'pizza': ['massa', 'queijo', 'molho'],
            'misto-quente': ['pao', 'queijo', 'presunto'],
            'coxinha': ['massa', 'frango'],
        }
        self.MINIMUM_INVENTORY = {
            'pao': 50,
            'carne': 50,
            'queijo': 100,
            'molho': 50,
            'presunto': 50,
            'massa': 50,
            'frango': 50,
        }
        self.orders = []

    def add_new_order(self, customer, order, day):
        ingredients_to_buy = self.get_quantities_to_buy()
        for ingredient in self.INGREDIENTS[order]:
            if ingredients_to_buy[ingredient] >=\
             self.MINIMUM_INVENTORY[ingredient]:
                return False
        self.orders.append([customer, order, day])

    def get_quantities_to_buy(self):
        used_ingredients = {
            'pao': 0,
            'carne': 0,
            'queijo': 0,
            'molho': 0,
            'presunto': 0,
            'massa': 0,
            'frango': 0,
        }
        for order in self.orders:
            for ingredient in self.INGREDIENTS[order[1]]:
                if used_ingredients[ingredient] >=\
                     self.MINIMUM_INVENTORY[ingredient]:
                    print('chegou')
                    del self.INGREDIENTS[order[1]]
                used_ingredients[ingredient] += 1
        return used_ingredients

    def get_available_dishes(self):
        quantities_to_buy = self.get_quantities_to_buy()
        soldout_dishes = set()
        for dish in self.INGREDIENTS.items():
            for ingredient in dish[1]:
                if quantities_to_buy[ingredient] >=\
                     self.MINIMUM_INVENTORY[ingredient]:
                    soldout_dishes.add(dish[0])
        all_dishes = set(self.INGREDIENTS.keys() - soldout_dishes)
        return all_dishes
