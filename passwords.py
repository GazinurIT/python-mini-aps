import string
import random
def run():
	while True:
		print("Это генератор паролей.")
		exit = input("Хотите сгенерировать пароль? Да/Нет: ")
		if exit == "Нет":
			break
		string.ascii_letters
		string.digits
		symbols = string.digits + string.ascii_letters
		random.choice(symbols)
		length = int(input("Введите длинну пароля: "))
		password = ""
		for i in range(length):
			password = password + random.choice(symbols)
		print(password)
