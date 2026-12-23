import time
class Hero:
	def __init__(self, name, damage, health):
		self.name = name
		self.damage = damage
		self.health = health

	def attack(self, target):
		hit = self.damage
		target.health = max(0, target.health - hit)
		print(f"{self.name} бьет {target.name} на {hit} урона,\n у {target.name} осталось {target.health} Hp")	
		time.sleep(1)	
	def is_aliive(self):
		if self.health <= 0:
			return False
		return True
def run():
	print("Создай первого героя")
	name1 = input("Введи имя: ")
	damage1 =int(input("Урон: "))
	health1 = int(input("Здороьве: "))

	print("Второй персонаж: ")
	name2 = input("Имя: ")
	damage2 = int(input("Урон: "))
	health2 = int(input("Здоровье: "))
	hero1 = Hero(name1, damage1, health1)
	hero2 = Hero(name2, damage2, health2)
	while hero1.is_aliive() and hero2.is_aliive():
		hero1.attack(hero2)
		if not hero2.is_aliive():
			print(f"Враг повержен, победил {hero1.name}")
			break
		hero2.attack(hero1)
		if not hero1.is_aliive():
			print(f"Враг повержен,победил {hero2.name}")
			break
			

			