import tkinter as tk
from tkinter import messagebox
import requests


class PrivatConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("ПриватБанк Конвертер")
        self.root.geometry("300x400")
        self.root.configure(padx=20, pady=20)

        self.selected_currency = tk.StringVar(root)
        self.selected_currency.set("USD")

        tk.Label(root, text="Сумма в UAH:", font=("Arial", 12)).pack(pady=10)
        self.amount_entry = tk.Entry(root, font=("Arial", 14), justify='center')
        self.amount_entry.pack(fill='x', pady=5)

        tk.Label(root, text="Конвертировать в:", font=("Arial", 12)).pack(pady=10)

        self.currency_options = ["USD", "EUR", "CHF"]
        self.menu = tk.OptionMenu(root, self.selected_currency, *self.currency_options)
        self.menu.config(font=("Arial", 11))
        self.menu.pack(fill='x', pady=5)

        self.btn = tk.Button(root, text="ПОСЧИТАТЬ", bg="#ffdb00", fg="black", font=("Arial", 12, "bold"), command=self.convert)
        self.btn.pack(pady=20, fill='x')

        self.result_label = tk.Label(root, text="0.00", font=("Arial", 18, "bold"), fg="#1e5128")
        self.result_label.pack(pady=10)

    def get_exchange_rate(self, target):
        url = "https://api.privatbank.ua/p24api/pubinfo?exchange&json&coursid=11"
        try:
            response = requests.get(url)
            data = response.json()
            for item in data:
                if item['ccy'] == target:
                    return float(item['sale'])
            return None
        except Exception:
            return None

    def convert(self):
        try:
            amount = float(self.amount_entry.get())
            currency = self.selected_currency.get()
            rate = self.get_exchange_rate(currency)

            if rate:
                result = amount / rate
                self.result_label.config(text=f"{result:.2f} {currency}")
            else:
                messagebox.showerror("Ошибка", f"Курс для {currency} сейчас недоступен")
        except ValueError:
            messagebox.showwarning("Ошибка", "Введите число (сумму)")


if __name__ == "__main__":
    root = tk.Tk()
    app = PrivatConverter(root)
    root.mainloop()