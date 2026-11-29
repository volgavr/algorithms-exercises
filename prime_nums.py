def sieve(n):
    primes = [] 

    for num in range(2, n + 1):
        is_prime = True  # Предполагаем, что текущее число простое
    
        # Проверяем делители только до квадратного корня из num
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False  # Нашли делитель — число составное
                break
            
        if is_prime:
            primes.append(num)
    
    return primes

# Проверяем по уже найденным простым числам

def sieve_cached(n):
    primes = [] 

    for num in range(2, n + 1):
        is_prime = True
        limit = int(num ** 0.5) # Проверяем делители только до квадратного корня из num
    
        # Идем по уже найденным простым числам
        for p in primes:
            if p > limit:      # Если дошли до корня — дальше проверять не нужно
                break
            if num % p == 0:   # Нашли делитель — число составное
                is_prime = False
                break
            
        if is_prime:
            primes.append(num)
    
    return primes

# Запуск

n = int(input("Введите N: "))
print("Простые числа (1): ", sieve(n))
print("Простые числа (2): ", sieve_cached(n))