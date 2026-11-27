import random
import time

def flip_coin():
    orel_count = 0
    reshka_count = 0

    print("=== МОНЕТКА: ОРЁЛ ИЛИ РЕШКА ===")
    print("Нажми Enter, чтобы подбросить монету (или введи 'выход' для завершения).\n")

    while True:
        cmd = input("Подбросить? [Enter]: ").strip().lower()
        if cmd in ("выход", "exit", "q"):
            break

        print("Монетка в воздухе...", end=" ", flush=True)
        time.sleep(0.8)

        result = random.choice(["ОРЁЛ", "РЕШКА"])
        if result == "ОРЁЛ":
            orel_count += 1
        else:
            reshka_count += 1

        print(f"Выпало: {result}!")
        print(f"(Всего бросков: {orel_count + reshka_count} | Орёл: {orel_count} | Решка: {reshka_count})\n")

    print("=== ГОТОВО ===")
    print(f"Итог — Орёл: {orel_count}, Решка: {reshka_count}")

if __name__ == "__main__":
    flip_coin()
