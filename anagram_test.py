# Вариант 1. Самый простой, сравниваем отсортированные строки
def is_anagram_simple(word1, word2):
    w1 = word1.lower().replace(" ", "")
    w2 = word2.lower().replace(" ", "")
    return sorted(w1) == sorted(w2)

# Вариант 2. Подсчет частоты вхождения символов
def is_anagram_fast(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    
    counts = {} # Создаем словарь для максимально быстрого доступа
    for char in s1:
        counts[char] = counts.get(char, 0) + 1
        
    for char in s2:
        if char not in counts or counts[char] == 0:
            return False
        counts[char] -= 1
    """
    Мы не проверяем, что везде остались нули,
    потому что дойти до конца цикла, не получив
    ноль по дороге, математически невозможно
    """
    return True

# Запуск

w1 = input("Введите первое слово: ")
w2 = input("Введите второе слово: ")

#print(f"Это{"" if is_anagram_simple(w1, w2) else " не"} анаграммы!")
print(f"Это{"" if is_anagram_fast(w1, w2) else " не"} анаграммы!")