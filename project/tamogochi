import random
import tkinter as tk

window = tk.Tk()
window.title("Виртуальный питомец")
window.geometry("400x600")

state = {'hunger': 50, 'mood': 50, 'energy': 50}
history = []
pet_name = 'Тио'

img = tk.PhotoImage(width=64,
                    height=64)
img.put("#ffaa00", to=(12, 24, 52, 56))
img.put("#ffaa00", to=(16, 10, 28, 24))
img.put("#ffaa00", to=(36, 10, 48, 24))
img.put("#000000", to=(22, 30, 42, 36))
img.put("#000000", to=(38, 30, 42, 36))
img.put("#ff6666", to=(28, 42, 36, 46))

pet_label = tk.Label(window, image=img)
pet_label.pack(pady=10)

status_label = tk.Label(window, text="",
                        font=("Arial", 11))
status_label.pack(pady=5)

mood_label = tk.Label(window, text="",
                      font=("Arial", 11))
mood_label.pack(pady=5)

energy_label = tk.Label(window, text="",
                      font=("Arial", 11))
mood_label.pack(pady=5)


def update_status():
   status_label['text'] = "{}  Голод: {}   Настроение: {}   Энергия: {}".format(
    pet_name, state['hunger'], state['mood'], state['energy'])
    

   if state['hunger'] > 80:
    mood_label["text"] = "{} очень голодный!!!".format(pet_name)
   elif state['mood'] < 30:
    mood_label["text"] = "{} грустно..".format(pet_name)
   elif state['energy'] < 20:
    mood_label["text"] = "{} устал".format(pet_name)
   else:
    mood_label["text"] = "{} веселый".format(pet_name)


def feed():
    if state['hunger'] < 10:
        print('Я не хочу кушать')
        return
    state['hunger'] = max(0, state['hunger'] - 30)
    state['mood'] = min(100, state['mood'] + 10)
    state['energy'] = min(100, state['energy'] + 5)
    history.append('покормлен')
    update_status()

def play():
     if state['energy'] < 20:
        print('Я слишком устал играть...')
        return
     state['mood'] = min(100, state['mood'] + 25)
     state['energy'] = max(0, state['energy'] - 20)
     state['hunger'] = min(100, state['hunger'] + 15)
     history.append('поиграл')
     update_status()

def sleep():
     state['energy'] = min(100, state['energy'] + 40)
     state['hunger'] = min(100, state['hunger'] + 10)
     state['mood'] = min(100, state['mood'] + 5)
     history.append('поспал')
     update_status()

def pass_time():
     state['hunger'] = min(100, state['hunger'] + 15)
     state['mood'] = max(0, state['mood'] - 10)
     state['energy'] = max(0, state['energy'] - 5)

event = random.random()
if event < 0.3:
        state["hunger"] = max(0, state["hunger"] - 10)
        print('Питомец нашёл что-то вкусное!')
elif event < 0.5:
        state["mood"] = max(0, state["mood"] - 15)
        print('Питомец грустит без внимания...')
elif event < 0.6:
        state["mood"] = max(0, state["mood"] - 20)
        energy = max(0, state["energy"] - 20)
        print('Питомец заболел!')
else:
        print('Прошёл день...')

        history.append('прошёл день')
        update_status()


def show_history():
    if not history:
        print('История пуста')
        return

    print('История действий:')
    if len(history) > 0:
        print('1.', history[0])
    if len(history) > 1:
        print('2.', history[1])
    if len(history) > 2:
        print('3.', history[2])
    if len(history) > 3:
        print('4.', history[3])
    if len(history) > 4:
        print('5.', history[4])


tk.Button(window, text="Покормить", width=25, command=feed).pack(pady=4)
tk.Button(window, text="Поиграть", width=25, command=play).pack(pady=4)
tk.Button(window, text="Уложить спать", width=25, command=sleep).pack(pady=4)
tk.Button(window, text="Пропустить время", width=25, command=pass_time).pack(pady=4)
tk.Button(window, text="История", width=25, command=show_history).pack(pady=4)

update_status()
window.mainloop()
