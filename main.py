
from add_product import add_product
from add_supplier import add_supplier
from check import check_updates

if __name__ == "__main__":
    while True:
        print("\nМеню:")
        print("1. Додати товар для моніторингу")
        print("2. Перевірити оновлення")
        print("3. Додати постачальника")
        print("0. Вийти")

        choice = input("Виберіть опцію: ")
        if choice == "1":
            add_product()
        elif choice == "2":
            check_updates()
        elif choice == "3":
            add_supplier()
        elif choice == "0":
            print("До побачення!")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")