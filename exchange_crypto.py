import requests
import json
from tkinter import *
from tkinter import messagebox as mb
from tkinter import ttk


def update_t_label(event):
    t_code = t_combobox.get()
    t_name = cur_t[t_code]
    t_label.config(text=t_name)

def update_b_label(event):
    b_code = b_combobox.get()
    b_name = cur_b[b_code]
    b_label.config(text=b_name)

def exchange():
    t_code= t_combobox.get()
    b_code= b_combobox.get()

    if t_code and b_code:
        try:
            url = (f'https://api.coingecko.com/api/v3/simple/price?ids={b_code}&vs_currencies={t_code}')
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if t_code.lower() in data [b_code]:
                exchange_rate = data[b_code][t_code.lower()]
                t_name = cur_t[t_code]
                b_name = cur_b[b_code]

                mb.showinfo('Курс обмена', f"Курс: {exchange_rate:.2f} {t_name} за 1 {b_name}")
            else:
                mb.showerror("Ошибка", f"Валюта {t_code} не найдена")
        except Exception as e:
            mb.showerror("Ошибка", f"Ошибка {e}")
    else:
        mb.showwarning("Внимание!", f"Выберите валюту")

cur_b = {
    'ethereum': "Ethereum",
    'bitcoin':"Bitcoin",
    'tether':"Tether",
    'binancecoin':"Binance Coin",
    'solana':"Solana",
    'ripple':"XRP",
    'cardano':"Cardano",
    'dogecoin':"Dogecoin",
    'polkadot':"Polkadot",
    'litecoin': "Litecoin"
}

cur_t={
'RUB': "Рубль",
'USD': "Американский доллар",
'EUR': "Евро",
'GBR': "Фунт",
'JPY': "Йена",
'CNY': "Юань",
'KZT': "Тенге",
'UZS': "Сум",
'CHF': "Франк",
'AED': "Дирхам",
'CAD': "Канадский доллар"
}

window = Tk()
window.title('Курс обмена криптовалют')
window.geometry('360x300')

Label(text="Криптовалюта").pack(padx=10, pady=10)
b_combobox = ttk.Combobox(values=list(cur_b.keys()))
b_combobox.pack(padx=10, pady=10)
b_combobox.bind("<<ComboboxSelected>>", update_b_label)
b_label = ttk.Label()
b_label.pack(padx=10, pady=10)

Label(text="Фиатная валюта").pack(padx=10, pady=10)
t_combobox = ttk.Combobox(values=list(cur_t.keys()))
t_combobox.pack(padx=10, pady=10)
t_combobox.bind("<<ComboboxSelected>>", update_t_label)

t_label = ttk.Label()
t_label.pack(padx=10, pady=10)


Button(text='Получить курс обмена', command = exchange).pack(padx=10, pady=10)
window.mainloop()