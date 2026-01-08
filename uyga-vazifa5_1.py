import os
os.system("cls")

cars = {
    "Malibu": 35000,
    "Spark": 12000,
    "Cobalt": 18000,
    "Tracker": 28000
}

maxs = max(cars.values())
min = min(cars.values())
normal =(maxs+min)//2
print(normal)