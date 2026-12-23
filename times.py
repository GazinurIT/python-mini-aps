import time
def run():
	while True:
		a = input("Хотите запустить таймер? Да/Нет: ")

		if a.lower() == "да":
			seconds = int(input("Введите секунды для таймера: "))
			while seconds > 0:
				print(f"Осталось {seconds} ")
				time.sleep(1)
				seconds = seconds - 1
				if seconds == 0:
					print("Таймер завершен")
						

		elif a.lower() == "нет":
			break