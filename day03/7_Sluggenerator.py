import re
title = input("Enter blog title:")

title = title.lower()

title = re.sub(r'[^a-z0-9]',"",title)

title = title.replace("","-")

print("Slug:",title)