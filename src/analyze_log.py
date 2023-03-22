import csv
from src.utils.get_orders_by_person import get_orders_by_person
from src.track_orders import TrackOrders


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
                calculate_hamburgers_ordered_by_arnaldo(all_data)
            dishes_never_ordered_by_joao =\
                get_dishes_never_ordered_by_joao(all_data)
            days_never_visited_by_joao =\
                get_days_never_visited_by_joao(all_data)
        with open('data/mkt_campaign.txt', 'w') as file:
            file.write(f"""{maria_favorite_dish}\n{hamburgers_ordered_by_arnaldo}
{dishes_never_ordered_by_joao}\n{days_never_visited_by_joao}\n""")
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo inexistente: '{path_to_file}'")


def get_maria_favorite_dish(orders):
    track_orders = TrackOrders()
    for order in orders:
        track_orders.add_new_order(order[0], order[1], order[2])
    return track_orders.get_most_ordered_dish_per_customer('maria')


def calculate_hamburgers_ordered_by_arnaldo(orders):
    hamburgers_ordered_by_arnaldo =\
        [order for order in orders if order[0] == 'arnaldo'
         and order[1] == 'hamburguer']
    return len(hamburgers_ordered_by_arnaldo)


def get_dishes_never_ordered_by_joao(orders):
    track_orders = TrackOrders()
    for order in orders:
        track_orders.add_new_order(order[0], order[1], order[2])
    return track_orders.get_never_ordered_per_customer('joao')


def get_days_never_visited_by_joao(orders):
    track_orders = TrackOrders()
    for order in orders:
        track_orders.add_new_order(order[0], order[1], order[2])
    return track_orders.get_days_never_visited_per_customer('joao')
