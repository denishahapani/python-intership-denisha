text = input("Enter a paragraph:")

words = text.split()

for word in words:
    if "@" in word:
        print(word)