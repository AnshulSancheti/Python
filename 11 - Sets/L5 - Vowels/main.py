def count_vowels(text):
    vowels = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}

    unique_vowels = set()
    count = 0
    for letter in text:
        if letter in vowels:
            count += 1
            unique_vowels.add(letter)

    return count, unique_vowels
