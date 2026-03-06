import csv

with open("clients.csv", "r") as csvfile:
    clients = list(csv.DictReader(csvfile))

print(clients)
####################################################  вывел список
target = "sellis@example.com"
phone = None

for client in clients:
    if client["email"] == target:
        first_name = client["first_name"]
        break
print(first_name)
######################################################  по емэйлу через цикл вывел имя

clients = {}
with open("clients.csv", "r") as csvfile:
    for row in csv.DictReader(csvfile):
        clients[row["email"]] = row["phone"]
target = "sellis@example.com"
print(clients[target])

######################################################### недостаток если нет совпадения вернет ошибку
target = "sellis@example.com"
with open("clients.csv", "r") as csvfile:
    clients = {row["email"]: row["last_name"] for row in csv.DictReader(csvfile)}
last_name = clients.get(target)
print(last_name)
################################################### через генератор создаем новый словарь и ищем фамилию по емэйлу
