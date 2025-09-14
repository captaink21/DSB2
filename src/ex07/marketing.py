import sys

clients = [
    'andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com'
]

participants = [
    'walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com'
]

recipients = [
    'andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'
]


def get_clients():
    return set(clients)


def get_participants():
    return set(participants)




def call_center():
    return get_clients() - set(recipients)


def potential_clients():
    return get_participants() - get_clients()


def loyalty_program():
    return get_clients() - get_participants()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit()

    task = sys.argv[1]

    if task == "call_center":
        print(call_center())
    elif task == "potential_clients":
        print(potential_clients())
    elif task == "loyalty_program":
        print(loyalty_program())
    else:
        print("Error: Invalid argument.", file=sys.stderr)
        sys.exit(1)
