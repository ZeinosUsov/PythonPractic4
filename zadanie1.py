text = input("Введите строку: ")

words = text.split()

word_count = len(words)
char_count = len(text)

longest_word = ""
for word in words:
    if len(word) > len(longest_word):
        longest_word = word

unique_words = list(set(words))
unique_words.sort()

print(f"Всего слов: {word_count}")
print(f"Всего символов: {char_count}")
print()
print(f"Самое длинное слово: '{longest_word.lower()}'")
print(f"Длина самого длинного слова: {len(longest_word)}")
print(f"Уникальных слов: {len(unique_words)}")

for word in unique_words:
    print(f"- {word.lower()}")

