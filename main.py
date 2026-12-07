import json
import random
import requests

API_URL = "https://api-colombia.com/api/v1/TypicalDish"
DESSERT_IDS = [30, 43, 50, 54, 61, 62, 65]


def dish_fetch(num):
    # Connect to API Colombia and get one dish as a dictionary
    url = f"{API_URL}/{num}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception:
        # Backup: read from the local JSON file if there is no internet
        try:
            with open("typical_dishes.json", "r", encoding="utf-8") as file:
                dishes = json.load(file)
            for dish in dishes:
                if dish["id"] == num:
                    return dish
        except Exception:
            return None
        return None


def show_dish(dish):
    if dish.get("department"):
        region = dish["department"]["name"]
    else:
        region = "Colombia"

    print("\n--------------------------------------------------")
    print(f"Dish #{dish['id']}: {dish['name']}")
    print(f"Departamento: {region}")
    print(f"Descripción: {dish.get('description', 'N/A')}")
    print(f"Ingredientes: {dish.get('ingredients', 'N/A')}")
    print("--------------------------------------------------")


def show_desserts():
    print("\n=== Restaurant Haru - Colombian Desserts Menu ===")
    for dish_id in DESSERT_IDS:
        dish = dish_fetch(dish_id)
        if dish:
            if dish.get("department"):
                region = dish["department"]["name"]
            else:
                region = "Colombia"
            print(f"  {dish['id']}. {dish['name']} ({region})")

    pick = input("\nType a dessert number to see details (or press Enter to go back): ").strip()
    if pick.isdigit():
        selected = dish_fetch(int(pick))
        if selected:
            show_dish(selected)
        else:
            print("Dessert not found.")


def show_full_menu():
    try:
        response = requests.get(API_URL)
        if response.status_code != 200:
            print("Could not load the menu right now.")
            return
        dishes = response.json()
    except Exception:
        print("Could not connect to API Colombia.")
        return

    # Save a local copy of the API JSON on this computer
    with open("typical_dishes.json", "w", encoding="utf-8") as file:
        json.dump(dishes, file, ensure_ascii=False, indent=2)

    print(f"\n=== Full Colombian Menu ({len(dishes)} dishes) ===")
    for dish in dishes:
        if dish.get("department"):
            region = dish["department"]["name"]
        else:
            region = "Colombia"
        print(f"  {dish['id']}. {dish['name']} - {region}")


def main():
    print("============================================================")
    print("                    RESTAURANT HARU")
    print("  Home of the culinary unification of highlight dishes")
    print("                     in Colombia")
    print("============================================================")

    while True:
        print("\nMenu Options:")
        print("1. Search a dish by number (1-68)")
        print("2. Colombian Desserts Menu (Postres)")
        print("3. See full Colombian menu")
        print("4. Chef Haru's random recommendation")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            num = input("Enter a dish number (1-68): ").strip()
            if num.isdigit():
                dish = dish_fetch(int(num))
                if dish:
                    show_dish(dish)
                else:
                    print("Dish not found. Try a number between 1 and 68.")
            else:
                print("Please enter a valid number.")

        elif choice == "2":
            show_desserts()

        elif choice == "3":
            show_full_menu()

        elif choice == "4":
            random_num = random.randint(1, 68)
            print("\nChef Haru recommends this Colombian classic:")
            dish = dish_fetch(random_num)
            if dish:
                show_dish(dish)
            else:
                print("Could not get a recommendation right now.")

        elif choice == "5":
            print("\nThank you for visiting Restaurant Haru! ¡Buen provecho!")
            break

        else:
            print("Invalid option, please choose 1 to 5.")


if __name__ == "__main__":
    main()
