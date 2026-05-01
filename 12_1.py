import json

f = open('pup.json', encoding='utf-8')
data = json.load(f)

for p in data["products"]:
    print("Название:", p["name"])
    print("Цена:", p["price"])
    print("Вес:", p["weight"])

    if p["available"] == True:
        print("В наличии")
    else:
        print("Нет в наличии!")

    print()