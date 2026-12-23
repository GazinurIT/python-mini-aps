def addition(a, b):
	return a + b
def subtraction(a, b):
	return a - b
def multiplication(a, b):
	return a * b
def division(a, b):
	return a / b
def run():
	while True:
		print("Калькулятор запущен.")
		print("Выберите действие:")
		print("1. Сложение - '+'' ")
		print("2. Вычитание - '-'' ")
		print("3. Умножение - '*'' ")
		print("4. Деление - '/'' ")
		print("5. Выход")
		c = input("Выбери: ")
		if c == "5":
			break
	
		print("-" * 30)
	
		try:
			a = int(input("Введите первое число: "))
			b = int(input("Введите второе число: "))
		except:
			print("Введи число!!!")
			continue

		if c == "1":
			print(f"Ответ: {addition(a, b)}")
		elif c == "2":
			print(f"Ответ: {subtraction(a,b)}")
		elif c == "3":
			print(f"Ответ: {multiplication(a, b)}")
		elif c == "4":
			print(f"Ответ: {division(a, b)}")
