sentence = input("Enter a sentence: ")
words = sentence.split()
frequency = {}
for word in words:
    word = word.lower()
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word frequencies:")
for word, count in frequency.items():
    print(f"{word}: {count}")   