import collections

pets = {
    1: {
        "Мухтар": {
            "Вид питомца": "Собака",
            "Возраст питомца": 9,
            "Имя владельца": "Павел"
        },
    },
    2: {
        "Каа": {
            "Вид питомца": "желторотый питон",
            "Возраст питомца": 19,
            "Имя владельца": "Саша"
        },
    },
}


def get_suffix(age):
    if age % 10 == 1 and age % 100 != 11:
        return "год"
    elif 2 <= age % 10 <= 4 and not (11 <= age % 100 <= 14):
        return "года"
    else:
        return "лет"


def get_pet(ID):
    return pets[ID] if ID in pets.keys() else False


def create():
    last = collections.deque(pets, maxlen=1)[0]  # последний ключ
    new_id = last + 1  # увеличиваем идентификатор на 1

    pet_name = input("Введите имя питомца: ")
    pet_type = input("Введите вид питомца: ")
    pet_age = int(input("Введите возраст питомца: "))
    owner_name = input("Введите имя владельца: ")

    pets[new_id] = {
        pet_name: {
            "Вид питомца": pet_type,
            "Возраст питомца": pet_age,
            "Имя владельца": owner_name
        }
    }
    print(f"Питомец '{pet_name}' добавлен с ID {new_id}.")


def read():
    ID = int(input("Введите ID питомца для просмотра: "))
    pet_info = get_pet(ID)

    if pet_info:
        for name, details in pet_info.items():
            age_suffix = get_suffix(details["Возраст питомца"])
            print(
                f"Это {details['Вид питомца']} по кличке '{name}'. Возраст питомца: {details['Возраст питомца']} {age_suffix}. Имя владельца: {details['Имя владельца']}.")
    else:
        print("Питомец не найден.")


def update():
    ID = int(input("Введите ID питомца для обновления: "))
    pet_info = get_pet(ID)

    if pet_info:
        pet_name = input("Введите новое имя питомца: ")
        pet_type = input("Введите новый вид питомца: ")
        pet_age = int(input("Введите новый возраст питомца: "))
        owner_name = input("Введите новое имя владельца: ")

        pets[ID] = {
            pet_name: {
                "Вид питомца": pet_type,
                "Возраст питомца": pet_age,
                "Имя владельца": owner_name
            }
        }
        print(f"Информация о питомце с ID {ID} обновлена.")
    else:
        print("Питомец не найден.")


def delete():
    ID = int(input("Введите ID питомца для удаления: "))
    if ID in pets:
        del pets[ID]
        print(f"Питомец с ID {ID} удалён.")
    else:
        print("Питомец не найден.")


def pets_list():
    for ID, pet_info in pets.items():
        for name, details in pet_info.items():
            age_suffix = get_suffix(details["Возраст питомца"])
            print(
                f"ID {ID}: Это {details['Вид питомца']} по кличке '{name}'. Возраст питомца: {details['Возраст питомца']} {age_suffix}. Имя владельца: {details['Имя владельца']}.")


if __name__ == "__main__":
    while True:
        command = input("Введите команду (create, read, update, delete, list, stop): ").lower()

        if command == 'create':
            create()
        elif command == 'read':
            read()
        elif command == 'update':
            update()
        elif command == 'delete':
            delete()
        elif command == 'list':
            pets_list()
        elif command == 'stop':
            break
        else:
            print("Неизвестная команда. Пожалуйста, попробуйте еще раз.")