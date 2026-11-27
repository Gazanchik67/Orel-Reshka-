import random
import time

def play_game():
    balance = 100
    wins = 0
    losses = 0

    print("=== ИГРА «ОРЁЛ И РЕШКА» ===")
    print(f"Твой стартовый баланс: {balance} монет.\n")

    while balance > 0:
        print(f"Баланс: {balance} | Побед: {wins} | Поражений: {losses}")
        bet_input = input("Сделай ставку (или введи 'выход' для завершения): ").strip().lower()

        if bet_input in ("выход", "exit", "q"):
            break

        if not bet_input.isdigit():
            print("Ошибка: введи целое число!\n")
            continue

        bet = int(bet_input)
        if bet <= 0 or bet > balance:
            print(f"Ставка должна быть от 1 до {balance}!\n")
            continue

        choice = input("Выбери сторону (1 — Орёл, 2 — Решка): ").strip().lower()
        if choice in ("1", "орел", "орёл"):
            player_side = "Орёл"
        elif choice in ("2", "решка"):
            player_side = "Решка"
        else:
            print("Неверный выбор! Введи 1 или 2.\n")
            continue

        print("Подбрасываем монетку...", end=" ", flush=True)
        time.sleep(1)

        result = random.choice(["Орёл", "Решка"])
        print(f"Выпало: {result}!")

        if player_side == result:
            balance += bet
            wins += 1
            print(f"Красава! Ты выиграл +{bet} монет.\n")
        else:
            balance -= bet
            losses += 1
            print(f"Не повезло! Ты проиграл -{bet} монет.\n")

    print("=== ИГРА ОКОНЧЕНА ===")
    print(f"Итоговый баланс: {balance} | Побед: {wins} | Поражений: {losses}")

if __name__ == "__main__":
    play_game()
