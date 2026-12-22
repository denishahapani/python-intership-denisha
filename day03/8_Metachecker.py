title = input("Enter meta title:")

description = input("Enter meta description:")

print("Title lenth:",len(title))
print("Description length:",len(description))

if len(title) > 60:
    print("Warning:Title is too long")

elif len(title) < 30:
    print("Warning: Title is too short")

if len(description) > 160:
    print("Warning: Description is too long")

elif len(description) < 70:
    print("Warning: Description is too short")