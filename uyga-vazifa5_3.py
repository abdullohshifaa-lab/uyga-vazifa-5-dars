import os
os.system('cls')

speed = {
    "Tesla": 250,
    "BMW": 240,
    "Mercedes": 260,
    "Audi": 230
}
sort = dict(sorted(speed.items(), key=lambda x: x[1], reverse=True))
print(sort)