text = input("Enter a Word:")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")