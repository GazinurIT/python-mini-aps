import calculator
import Play
import passwords
import zam
import times
import vik
import f
import sea
while True:
	print("Добро пожалрвать, это Главное меню.")
	print("Выберите действие: ")
	print("1. Калькулятор")
	print("2. Игра: Угадай число")
	print("3. Генератор паролей")
	print("4. Заметки")
	print("5. Викторина")
	print("6. Таймер")
	print("7. Битва героев")
	print("8. Сортировка, бинарный поиск")
	print("9. Выход")
	c = input("Выбери пункт: ")
	if c == "1":
		calculator.run()
	elif c == "2":
		Play.run()
	elif c == "3":
		passwords.run()
	elif c == "4":
		zam.run()
	elif c == "5":
		vik.run()
	elif c == "6":
		times.run()
	elif c == "7":
		f.run()
	elif c == "8":
		sea.run()
	elif c == "9": 
		print("Ну и вали")
		break
	else:
		print("Неверный выбор") 
	
	
	