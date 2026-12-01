#первый код 
x = int(input("Введите число x: "))
y = int(input("Введите число y: "))
print(x, "в степени", y, "=", x ** y)
#второй код
count = 0
for n in range(100, 1000):
    a = n // 100        # сотни
    b = n // 10 % 10    # десятки
    c = n % 10          # единицы
    if a == b or b == c or a == c:
        count += 1
print("Количество чисел:", count) #результат 252
#третий код
count = 0
for n in range(100, 10000):
    s = str(n)
    if len(set(s)) == len(s):   # все цифры разные
        count += 1
print("Количество чисел:", count) #результат 648
#четвертый код 
n = int(input("Введите число: "))
result = ""
for digit in str(abs(n)):
    if digit not in "36":
        result += digit
if result == "":
    result = "0"
print(int(result))
