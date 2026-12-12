from math import factorial

'''
Примечание к домашней работе:
1)Просьба нажать Enter и input() введены исключительно для устранения визуального шума.
2)Формулы и пояснения к функциям приведены на прикреплённых фото
'''

def start():
    while True:
        print("Выберите способ задания алфавита:")
        print("1. Использовать английский алфавит (A-Z).")
        print("2. Ввести собственный алфавит.")
        print("0. Выйти из программы.")
        answer = input("Ваш выбор: ")
        if answer.strip() == '0':
            break
        elif answer.strip() == '1':
            alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            start_2(alphabet)
        elif answer.strip() == '2':
            alphabet = input('Введите алфавит: ').strip()
            if len(alphabet) == 0:
                print("Вы не ввели алфавит, нажмите Enter и попробуйте ещё раз")
                input()
                continue
            if len(set(alphabet)) != len(alphabet):
                print("В алфавите не должно быть повторяющихся символов, нажмите Enter и попробуйте ещё раз")
                input()
                continue
            start_2(alphabet)
        else:
            print("Неверный ввод, вам нужно ввести 1 или 2, нажмите Enter, чтобы продолжить")
            input()
            continue

def start_2(alphabet):
    while True:
        print("Введите 1, если хотите начать с перестановки в число и 2, если с числа в перестановку (0 для возврата к выбору алфавита)")
        request_1 = input("Ваш выбор: ")
        if request_1.strip() == '0':
            break
        elif request_1.strip() == '1':
            request_2 = input().strip()
            if len(set(request_2)) != len(request_2):
                print("Вы ввели не перестановку, все символы должны быть уникальны, нажмите Enter, чтобы продолжить")
                input()
                continue
            if len(request_2) != len(alphabet):
                print("Вы ввели не перестановку, количество символов разнится с алфавитом, нажмите Enter, чтобы продолжить")
                input()
                continue
            if set(request_2) != set(alphabet):
                extra = set(request_2) - set(alphabet)
                print(f"Все символы должны принадлежать алфавиту. Ваши символы не из алфавита: {''.join(sorted(extra))}, нажмите Enter, чтобы продолжить")
                input()
                continue
            number = permutation_to_number(alphabet, request_2)
            print(f"Номер вашей перестановки: {number}")
            input("Нажмите Enter, чтобы вернуться к началу")
            break
        elif request_1.strip() == '2':
            try:
                request_2 = int(input().strip())
            except ValueError:
                print("Вы ввели не число, нажмите Enter, чтобы попробовать ещё раз")
                input()
                continue
            if request_2 < 1 or request_2 > factorial(len(alphabet)):
                print("Такого номера перестановки не существует, нажмите Enter и попробуйте ещё раз")
                input()
                continue
            permutation = number_to_permutation(alphabet, request_2)
            print(f"Перестановка под вашим номером: {permutation}")
            input("Нажмите Enter, чтобы вернуться к началу")
            break
        else:
            print("Неверный ввод, вам нужно ввести 1 или 2, нажмите Enter, чтобы продолжить")
            input()
            continue

def permutation_to_number(alphabet, request):
    number = 1
    for i in range(1, len(request) + 1):
        free_values = sum(
            1 for q in range(i, len(request))
            if alphabet.index(request[q]) < alphabet.index(request[i - 1])
            )
        number += free_values * factorial(len(request) - i)
    return number
def number_to_permutation(alphabet, number):
    permutation = ''
    while len(alphabet) > 0:
        block_size = factorial(len(alphabet)-1)
        index = (number -1) // block_size
        permutation += alphabet[index]
        number -= index * block_size
        alphabet = alphabet[:index] + alphabet[index+1:]
    return permutation
start()
