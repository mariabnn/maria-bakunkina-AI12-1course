import random
uron = 0
otvet = "Да"
while True:
    kubik1 = random.randint(1, 20)
    kubik2 = random.randint(1, 20)
    print("Первый кубик:", kubik1)
    print("Второй кубик:", kubik2)
    s = kubik1 + kubik2
    if kubik1 == kubik2:
        if kubik1 == 20:
            print("Критический успех! Дракон повержен!")
        elif kubik1 == 1:
            print("Критический провал! Вы попали в ловушку!")
            uron += 10
        else:
            print("Выпал дубль!")
            uron += s * 2
    elif s == 3 or s == 40:
        print("Легендарный бросок!")
    else:
        print("Обычный ход. Сумма:", s)
        uron += s * 2
    print("Общий урон:", uron)
    otvet = input("Бросить ещё? (да/нет): ")
    if otvet == "нет":
        break
print("Игра окончена!")
print("Итоговый урон:", uron)

