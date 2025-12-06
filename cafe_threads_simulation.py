
import threading
import time
import random

names = ["Аня", "Борис", "Вика", "Глеб", "Дарина", "Егор", "Женя"]
drinks = ["Капучино", "Эспрессо", "Латте", "Чай", "Матча", "Какао", "Лимонад"]

random.shuffle(drinks)
assignments = list(zip(names, drinks))  # [(name, drink), ...]

styles = {}

print("Назначения (кто какой напиток получает):")
for name, drink in assignments:
    print(f"  {name} -> {drink}")
print("\n--- Симуляция поведения в кафе ---\n")

def visit_cafe(name, drink):
    # 1. Вход
    print(f"[{name}] Заходит в кафе.")
    time.sleep(0.3)

    # 2. Подход к бариста и заказ
    print(f"[{name}] Заказывает: {drink}.")
    time.sleep(0.4)

    # 3. Решает пить внутри или брать с собой
    takeaway = random.choice([True, False])
    styles[name] = "takeaway" if takeaway else "inside"

    # 4. Ожидание приготовления (разное время)
    prep_time = random.uniform(0.5, 1.5)
    print(f"[{name}] Ожидает {prep_time:.2f}s приготовления.")
    time.sleep(prep_time)

    if takeaway:
        # Получил и ушёл
        print(f"[{name}] Получил {drink} на вынос и уходит.")
        time.sleep(0.2)
    else:
        # Сел внутри
        sit_time = random.uniform(1.0, 3.0)
        print(f"[{name}] Сел за столик и пьёт {drink} ({sit_time:.2f}s).")
        time.sleep(sit_time)
        print(f"[{name}] Закончил {drink}, встаёт и уходит.")

    # 5. Выход
    print(f"[{name}] Вышел из кафе.")

threads = []
for name, drink in assignments:
    t = threading.Thread(target=visit_cafe, args=(name, drink))
    t.start()
    threads.append(t)
    time.sleep(0.15)

for t in threads:
    t.join()

print("\n--- Итог: кто что пил и как ---")
for name, drink in assignments:
    print(f"  {name}: {drink} — {styles.get(name)}")
