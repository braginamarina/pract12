import json

f = open('pup.json', encoding='utf-8')
data = json.load(f)

name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
available = input("Есть в наличии? ") == "да"

data["products"].append({
    "name": name,
    "price": price,
    "weight": weight,
    "available": available
})

f = open('pup.json', 'w', encoding='utf-8')
json.dump(data, f)

for p in data["products"]:
    print("Название:", p["name"])
    print("Цена:", p["price"])
    print("Вес:", p["weight"])
    if p["available"]:
        print("В наличии")
    else:
        print("Нет в наличии!")
    print()