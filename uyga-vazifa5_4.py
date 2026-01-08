import os
os.system('cls')

professions = {
    "Bill Gates": "Dasturchi",
    "Cristiano Ronaldo": "Futbolchi",
    "Elon Musk": "Tadbirkor",
    "Messi": "Futbolchi"
}
ism = input("ism kiriting")
for k, v in professions.items():
    if k == ism:
        print(v)