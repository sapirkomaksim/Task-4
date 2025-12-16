import os

FILE_NAME = "orders.csv"
MENU = {
    1: {"name": "Кава", "price": 40},
    2: {"name": "Булочка", "price": 25},
    3: {"name": "Сендвіч", "price": 60},
    4: {"name": "Чай", "price": 20},
    5: {"name": "Шоколадка", "price": 35}
}

def main():
    # 1. історія
    orders = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(";")
                if len(parts) == 4:
                    orders.append({
                        "id": int(parts[0]),
                        "date": parts[1],
                        "items": parts[2],
                        "total": int(parts[3])
                    })

    while True:
        print(f"\nСтудентський буфет (Замовлень: {len(orders)})")
        print("1. Меню")
        print("2. Нове замовлення")
        print("3. Історія замовлень")
        print("4. Загальна виручка")
        print("5. Вихід")
        
        cmd = input(">>> ")

        if cmd == "1":
            # меню
            print("\nМеню")
            for k, v in MENU.items():
                print(f"{k}. {v['name']} — {v['price']} грн")

        elif cmd == "2":
            # створення замовлення
            date_in = input("Введіть дату (рррр-мм-дд): ")
            print("Меню: " + ", ".join([f"{k}-{v['name']}" for k, v in MENU.items()]))
            user_choices = input("Номери страв через пробіл (напр. 1 3): ").split()
            
            current_items = []
            current_total = 0
            
            for c in user_choices:
                if c.isdigit() and int(c) in MENU:
                    item = MENU[int(c)]
                    current_items.append(item['name'])
                    current_total += item['price']
            
            if current_items:
                # генерація айді
                new_id = orders[-1]["id"] + 1 if orders else 1
                items_str = ",".join(current_items)
                
                # додаємо в список
                orders.append({
                    "id": new_id,
                    "date": date_in,
                    "items": items_str,
                    "total": current_total
                })
                
                # дописуємо у файл
                with open(FILE_NAME, "a", encoding="utf-8") as f:
                    f.write(f"{new_id};{date_in};{items_str};{current_total}\n")
                
                print(f"✅ Замовлено: {items_str}. Сума: {current_total} грн.")
            else:
                print("❌ Нічого не обрано або невірні номери.")

        elif cmd == "3":
            # перегляд всіх замовлень
            print("\nІсторія")
            print(f"{'ID':<3} | {'ДАТА':<12} | {'СУМА':<6} | СТРАВИ")
            for o in orders:
                print(f"{o['id']:<3} | {o['date']:<12} | {o['total']:<6} | {o['items']}")

        elif cmd == "4":
            # виручка
            revenue = sum(o['total'] for o in orders)
            print(f"\n💰 Загальна виручка: {revenue} грн")

        elif cmd == "5":
            print("Робота завершена.")
            break

if __name__ == "__main__":
    main()