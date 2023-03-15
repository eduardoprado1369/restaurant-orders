import csv
from src.utils.get_orders_by_person import get_orders_by_person


def analyze_log(path_to_file: str):
    if not path_to_file.endswith('.csv'):
        raise FileNotFoundError(f"Extensão inválida: '{path_to_file}'")
    try:
        with open(path_to_file, encoding="utf-8") as file:
            file_reader = csv.reader(file)
            headers, *data = file_reader
            all_data = headers + data
            maria_favorite_dish = get_maria_favorite_dish(all_data)
            hamburgers_ordered_by_arnaldo =\
                calculate_hamurgers_ordered_by_arnaldo(all_data)
            dishes_never_ordered_by_joao =\
                get_dishes_never_ordered_by_joao(all_data)
            days_never_visited_by_joao =\
                get_days_never_visited_by_joao(all_data)
        with open('data/mkt_campaign.txt', 'w') as file:
            file.write(f"""{maria_favorite_dish}\n{hamburgers_ordered_by_arnaldo}
{dishes_never_ordered_by_joao}\n{days_never_visited_by_joao}\n""")
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo inexistente: '{path_to_file}'")


def get_maria_favorite_dish(data):
    orders_from_maria = get_orders_by_person(data, 'maria')
    dishes_by_number_of_orders = dict()
    for order in orders_from_maria:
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


def calculate_hamurgers_ordered_by_arnaldo(orders):
    orders_from_arnaldo = get_orders_by_person(orders, 'arnaldo')
    hamburgers_ordered_by_arnanldo = 0
    for order in orders_from_arnaldo:
        if order[1] == 'hamburguer':
            hamburgers_ordered_by_arnanldo += 1
    return hamburgers_ordered_by_arnanldo


def get_dishes_never_ordered_by_joao(orders):
    all_dishes = set()
    for order in orders:
        if len(order[1]) > 1:
            all_dishes.add(order[1])
    print(all_dishes)
    orders_from_joao = get_orders_by_person(orders, 'joao')
    dishes_ordered_by_joao = set()
    for order in orders_from_joao:
        dishes_ordered_by_joao.add(order[1])
    return all_dishes.difference(dishes_ordered_by_joao)


def get_days_never_visited_by_joao(orders):
    all_days = set()
    for order in orders:
        if len(order[2]) > 1:
            all_days.add(order[2])
    orders_from_joao = get_orders_by_person(orders, 'joao')
    days_visited_by_joao = set()
    for order in orders_from_joao:
        days_visited_by_joao.add(order[2])
    return all_days.difference(days_visited_by_joao)
