import random

mas = []

for i in range(7):
    mas.append(random.randint(3, 6))

print("Масив:", mas)
print("Сума елементів:", sum(mas))