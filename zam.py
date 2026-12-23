zametki = []
def run():
	while True:
		print("Это заметки, здесь можно ввести текст.")
		print("Выберито что хотите сделать:")
		print("1. Добавить в заметку. \n2. Изменить. \n3. Удалить. \n4. Вывести всю заметку. \n5. Выход.")
		a = input("Введите действие: ")
		
		while True:		
			if a == "1":
				b = input("Введите текст: ")
				zametki.append(b)
				break
			elif a == "4":
				for i, j in enumerate(zametki):
					print(f"{i}: {j}")
				break
			elif a == "5":
				break
			elif a == "3":
					s = int(input("Введите идндекс списка, чтобы удалить: "))
					zametki.pop(s)
					break
			elif a == "2":
				s = int(input("Введите индекс которого хотите изменить: "))
				newtext = input("Введите новый текст: ")
				zametki[s] = newtext
				break
				
