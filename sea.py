import random
def generate_list(size):
	numbers = []
	for i in range(size):
		numbers.append(random.randint(1, 100))
	return numbers
def run():
	
	mylist = generate_list(10)
	print(mylist)
	while True:
		sorted_list = selection_sort(mylist)
		print(sorted_list)
		target = int(input("Введите число для поиска: "))
		result = binary_search(sorted_list, target)
		if result == -1:
			print("Ошибка, такого числа нету")
		else:
			print(f"Это чисдо на позиции {result}")
def selection_sort(numbers):
	for i in range(len(numbers)):
		min_index = i
		for j in range(i + 1, len(numbers)):
			if numbers[j] < numbers[min_index]:
				min_index = j
		numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
	return numbers
				
def binary_search(numbers, target):
	low = 0
	high = len(numbers) - 1
	while low <= high:
		mid = (low + high) // 2
		if numbers[mid] > target:
			high = mid - 1
		if numbers[mid] < target:
			low = mid + 1
		if numbers[mid] == target:
			return mid
	return -1
