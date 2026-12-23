def run():
	questions = {
	"Столица Японии?": "Токио"}
	print("Добро пожаловать в викторину")
	print("Начать? Да/Нет ")
	a = input("\n")
	score = 0

	
	if a == "Да" or a == "да":
		
		for question, answers in questions.items():
			print(f"Вопрос: {question}")
			answer = input("Введите ответ: ")
			if answer.lower() == answers.lower():
				print(f"Правильно. Ответ: {answers}")
				score = score + 1
			else:
				print(f"Неправильно. Ответ: {answers}")
	elif a == "нет" or a == "Нет":
		print("Перехожу в главное меню")
			
	
			
