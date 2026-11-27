import random
chislo = random.randint(10, 99)
popitki = 0
while True:
    otvet = int(input("Угадай число от 10 до 99: "))
    popitki +=  1
    if otvet < chislo:
        print("Теплее")
    elif otvet > chislo:
        print("Холоднее")
    else:
        print("Ты угадал!")
        print("Количество попыток:", popitki)
        break
