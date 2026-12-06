import tkinter as tk
from tkinter import messagebox


def key(s):
    k = [int(x) for x in s.replace('–', '-').split('-')]
    if min(k) < 1 or len(set(k)) != len(k) or max(k) > len(k):
        raise ValueError('Неверный ключ: ' + s)
    return k


def blocks(t, n):
    t += '_' * (-len(t) % n)
    return [t[i:i + n] for i in range(0, len(t), n)]


def encrypt(t, k1, k2):
    res, tabs = '', []
    for b in blocks(t, len(k1) * len(k2)):
        tab = [''] * len(k1)
        for i, r in enumerate(k1):
            tab[r - 1] = b[i * len(k2):(i + 1) * len(k2)]
        res += ''.join(row[c - 1] for c in k2 for row in tab)
        tabs.append(tab)
    return res, tabs


def decrypt(t, k1, k2):
    res, tabs = '', []
    for b in blocks(t, len(k1) * len(k2)):
        cols = {c: b[i * len(k1):(i + 1) * len(k1)] for i, c in enumerate(k2)}
        tab = [''.join(cols[c + 1][r] for c in range(len(k2))) for r in range(len(k1))]
        res += ''.join(tab[r - 1] for r in k1)
        tabs.append(tab)
    return res, tabs


def show(widget, tabs):
    widget.delete('1.0', tk.END)
    for tab in tabs:
        widget.insert(tk.END, '   ' + ' '.join(str(c + 1) for c in range(len(tab[0]))) + '\n')
        for r, row in enumerate(tab):
            widget.insert(tk.END, f'{r + 1}  ' + ' '.join(row) + '\n')
        widget.insert(tk.END, '\n')


def side(row, title):
    tk.Label(root, text=title, font='Arial 10 bold').grid(row=row, column=0, columnspan=2, sticky='w', pady=(8, 0))
    e = []
    for i, (name, val) in enumerate([('Ключ k1', '3-2-1-6-5-4'), ('Ключ k2', '3-1-2-4')]):
        tk.Label(root, text=name).grid(row=row + 1 + i, column=0, sticky='w')
        e.append(tk.Entry(root, width=40))
        e[-1].insert(0, val)
        e[-1].grid(row=row + 1 + i, column=1, sticky='w')
    tab = tk.Text(root, width=20, height=8, font='Courier 11')
    tab.grid(row=row + 3, column=1, sticky='w', pady=4)
    tk.Label(root, text='Шифротаблица').grid(row=row + 3, column=0, sticky='nw')
    return e[0], e[1], tab


def run(func, k1e, k2e, src, out, tab):
    try:
        res, tabs = func(src.get().upper().replace(' ', '_'), key(k1e.get()), key(k2e.get()))
    except ValueError as err:
        return messagebox.showerror('Ошибка', str(err))
    out.delete(0, tk.END)
    out.insert(0, res)
    show(tab, tabs)

def clear(*widgets):
    for w in widgets:
        w.delete('1.0', tk.END) if isinstance(w, tk.Text) else w.delete(0, tk.END)


root = tk.Tk()
root.title('Шифрование методом перестановки')

tk.Label(root, text='Исходный текст').grid(row=0, column=0, sticky='w')
src = tk.Entry(root, width=40, fg='red')
src.insert(0, 'Моныч Роман Алексеевич')
src.grid(row=0, column=1, sticky='w')

r1, r2, r_tab = side(1, 'Работа на стороне респондента')
tk.Label(root, text='Зашифрованный текст').grid(row=5, column=0, sticky='w')
cipher = tk.Entry(root, width=40, fg='red')
cipher.grid(row=5, column=1, sticky='w')
tk.Button(root, text='Шифровать', width=25, command=lambda: run(encrypt, r1, r2, src, cipher, r_tab)).grid(row=1, column=2, padx=10)
tk.Button(root, text='Очистить', width=25, command=lambda: clear(r_tab, cipher)).grid(row=2, column=2)
tk.Button(root, text='Передать шифровку резиденту', width=25,
          command=lambda: (clear(received), received.insert(0, cipher.get()))).grid(row=5, column=2)

r3, r4, d_tab = side(6, 'Работа на стороне резидента')
tk.Label(root, text='Полученный текст').grid(row=10, column=0, sticky='w')
received = tk.Entry(root, width=40, fg='red')
received.grid(row=10, column=1, sticky='w')
tk.Label(root, text='Расшифрованный текст').grid(row=11, column=0, sticky='w')
plain = tk.Entry(root, width=40, fg='red')
plain.grid(row=11, column=1, sticky='w', pady=(0, 8))
tk.Button(root, text='Дешифровать', width=25, command=lambda: run(decrypt, r3, r4, received, plain, d_tab)).grid(row=7, column=2)
tk.Button(root, text='Очистить', width=25, command=lambda: clear(d_tab, received, plain)).grid(row=8, column=2)

root.mainloop()