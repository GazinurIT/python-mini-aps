import random
import datetime
def run():
	while True:
		exit = input("Хотите играть? Да/Нет: ")
		if exit == "Нет":
			break
		
		
		while True:
			src = random.randint(1,100)
			i = 0
			count = 7
			f = 0
			print("Привет, добро пожаловать в игру, угадай число. ")
			while True:
				try:
					x = int(input("Угадай число: "))
				except:
					print("Это не число, введи число!")
					continue
				b = random.randint(2, 20)
				c = random.randint(2, 20)
				
		
				if x == src:
					print("Good, Lev Tigr")
					break
	
				elif x != src:
					i = i + 1
					count = count -1
					print(f"Реши пример и получишь подсказку: {b} * {c} + {i} ")
					a = int(input("Введи ответ примера: "))
					s = b * c + i
					if a == s:
						if x > src and f == 0:
							src_str = str(src)
							first_digit = src_str[0]
							print(f"первое число загадонного {first_digit}")
							f = f +1
						elif x > src:
							print(f"Загаданное число меньше чем {x}, осталось попыток {count}, попытка номер {i}")
						else:
								print(f"Загаданное число больше чем {x}, осталось попыток {count}, попытка номер {i}")
					elif a != s:
						print("Тупой, нету подсказки!!!")
				if count == 0:
					print("Ты проиграл!")
					break
		else:
			print("Некорректное действие!!!")
