import random 

def generate_email():
    random_number = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    return f"Artem_Groshkov_30_{random_number}@yandex.ru"



