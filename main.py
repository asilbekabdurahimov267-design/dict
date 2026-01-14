print("Pro Task 1")

tovarlar = {
    "Chiroq": "12345",
    "Jadval": "23456",
    "Divan": "34567",
    "Kafedra": "45678",
}

dokon = {
    "12345": [{"miqdori": 27, "narx": 42}],
    "23456": [{"miqdori": 22, "narx": 510}, {"miqdori": 32, "narxi": 520}],
    "34567": [{"miqdori": 2, "narxi": 1200}, {"miqdori": 1, "narxi": 1150}],
    "45678": [{"miqdori": 50, "narx": 100}, {"miqdori": 12, "narx": 95}, {"miqdori": 43, "narx": 97}],
}

for item_name, code in tovarlar.items():
    total_qty = 0
    total_price = 0
    for product in dokon[code]:
        price = product.get("narx") or product.get("narxi")
        qty = product["miqdori"]
        total_qty += qty
        total_price += price * qty
    print(f"{item_name}: jami soni = {total_qty}, jami narxi = {total_price}")



print("\nTask 1: Shaharlar va masofa")

shaharlar = {
    "Moskva": (550, 370),
    "London": (510, 510),
    "Parij": (480, 480),
}
print("Shaharlar:", shaharlar)

x = {'M': 550, 'L': 510, 'P': 480}
y = {'M': 370, 'L': 510, 'P': 480}

masofa = {
    "Moskva-London": ((x['M'] - x['L'])**2 + (y['M'] - y['L'])**2)**0.5,
    "Moskva-Parij": ((x['M'] - x['P'])**2 + (y['M'] - y['P'])**2)**0.5,
    "Parij-London": ((x['P'] - x['L'])**2 + (y['P'] - y['L'])**2)**0.5
}
print("Masofa:", masofa)



print("\nTask 2: Average calculation")

raqam = [1, 2, 3, 4, 5, 6, 7, 8, 9]
avg = sum(raqam) / len(raqam)
print("O'rtacha qiymat:", avg)



print("\nStandart Task 1: Squares of numbers")

ko = int(input("Istalgan sonni kriting: "))
squares = [(x, x**2) for x in range(1, ko+1)]
print("Squares:", squares)


print("\nStandart Task 2: Dictionary example")

example_dict = {6: 1, 5: 2, 7: 3, 9: 4, 2: 5}
print(example_dict)


print("\nStandart Task 3: Zip two lists into dictionary")

list1 = [1, 2, 3]
list2 = [4, 5, 6]
zipped_dict = dict(zip(list1, list2))
print(zipped_dict)
