def sieve_of_eratosthenes(n):
    primes = [True] * (n + 1) # создает список из n + 1 элементов, где каждый элемент изначально равен True
    primes[0] = primes[1] = False # 1 не счиатется простым 
    
    for i in range(2, int(n ** 0.5) + 1):
        if primes[i]:
            for j in range(i * i, n + 1, i): # функция range(Start, End, Step) не включает End, поэтому n + 1
                primes[j] = False
                
    result = []
    for i, is_p in enumerate(primes): # Функция enumerate берет наш список из True и False и выдает элементы парами: (индекс, значение): (0, False) (1, False)
            if is_p == True:
                result.append(i)
    return result
# То же самое, в одну строчку  
# return [i for i, is_p in enumerate(primes) if is_p]


# Запуск

n = int(input("Введите N: "))
print("Простые числа: ", sieve_of_eratosthenes(n))