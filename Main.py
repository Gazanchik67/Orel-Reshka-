import tkinter as tk
import random


class CoinFlipApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Орёл или Решка")
        self.root.geometry("360x440")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.orel_count = 0
        self.reshka_count = 0
        self.is_flipping = False

        # Заголовок
        self.title_label = tk.Label(
            root,
            text="ОРЁЛ ИЛИ РЕШКА",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4"
        )
        self.title_label.pack(pady=(20, 10))

        # Холст для отрисовки монеты
        self.canvas = tk.Canvas(
            root,
            width=180,
            height=180,
            bg="#1e1e2e",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        # Рисуем саму монету
        self.coin_outer = self.canvas.create_oval(
            15, 15, 165, 165,
            fill="#f9e2af",
            outline="#fab387",
            width=6
        )
        self.coin_text = self.canvas.create_text(
            90, 90,
            text="?",
            font=("Segoe UI", 24, "bold"),
            fill="#1e1e2e"
        )

        # Текст результата
        self.result_label = tk.Label(
            root,
            text="Нажми кнопку, чтобы решить",
            font=("Segoe UI", 12),
            bg="#1e1e2e",
            fg="#a6adc8"
        )
        self.result_label.pack(pady=(5, 15))

        # Кнопка броска
        self.flip_button = tk.Button(
            root,
            text="Подбросить монетку",
            font=("Segoe UI", 12, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            activebackground="#74c7ec",
            activeforeground="#11111b",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.start_flip
        )
        self.flip_button.pack(pady=5)

        # Счётчик статистики
        self.stats_label = tk.Label(
            root,
            text="Орёл: 0   |   Решка: 0",
            font=("Segoe UI", 11),
            bg="#1e1e2e",
            fg="#bac2de"
        )
        self.stats_label.pack(pady=(15, 5))

        # Кнопка сброса счёта
        self.reset_button = tk.Button(
            root,
            text="Сбросить счёт",
            font=("Segoe UI", 9),
            bg="#313244",
            fg="#cdd6f4",
            activebackground="#45475a",
            activeforeground="#cdd6f4",
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.reset_stats
        )
        self.reset_button.pack(pady=5)

    def start_flip(self):
        if self.is_flipping:
            return
        self.is_flipping = True
        self.flip_button.config(state="disabled")
        self.result_label.config(text="Монетка в воздухе...", fg="#f9e2af")
        self.animate_flip(0, 12)

    def animate_flip(self, step, total_steps):
        if step < total_steps:
            # Имитация вращения через сжатие ширины овала
            phases = [15, 45, 75, 45]
            offset = phases[step % len(phases)]
            self.canvas.coords(self.coin_outer, offset, 15, 180 - offset, 165)

            if step % 2 == 0:
                self.canvas.itemconfig(self.coin_text, text="ОРЁЛ", font=("Segoe UI", 14, "bold"))
            else:
                self.canvas.itemconfig(self.coin_text, text="РЕШКА", font=("Segoe UI", 14, "bold"))

            self.root.after(60, self.animate_flip, step + 1, total_steps)
        else:
            self.finish_flip()

    def finish_flip(self):
        self.canvas.coords(self.coin_outer, 15, 15, 165, 165)
        result = random.choice(["ОРЁЛ", "РЕШКА"])

        if result == "ОРЁЛ":
            self.orel_count += 1
            self.canvas.itemconfig(self.coin_outer, fill="#f9e2af", outline="#fab387")
            self.result_label.config(text="Выпал ОРЁЛ!", fg="#a6e3a1")
        else:
            self.reshka_count += 1
            self.canvas.itemconfig(self.coin_outer, fill="#94e2d5", outline="#89dceb")
            self.result_label.config(text="Выпала РЕШКА!", fg="#89dceb")

        self.canvas.itemconfig(self.coin_text, text=result, font=("Segoe UI", 22, "bold"))
        self.stats_label.config(text=f"Орёл: {self.orel_count}   |   Решка: {self.reshka_count}")

        self.is_flipping = False
        self.flip_button.config(state="normal")

    def reset_stats(self):
        if self.is_flipping:
            return
        self.orel_count = 0
        self.reshka_count = 0
        self.canvas.itemconfig(self.coin_outer, fill="#f9e2af", outline="#fab387")
        self.canvas.itemconfig(self.coin_text, text="?", font=("Segoe UI", 24, "bold"))
        self.result_label.config(text="Счёт сброшен", fg="#a6adc8")
        self.stats_label.config(text="Орёл: 0   |   Решка: 0")


if __name__ == "__main__":
    root = tk.Tk()
    app = CoinFlipApp(root)
    root.mainloop()
