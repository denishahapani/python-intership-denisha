# Task 2: Keyword Cleaner

# 25 messy keywords
messy_keywords = [
    " Python Course ",
    "WEB DEVELOPMENT",
    "  SEO Training",
    "Digital Marketing ",
    "Python Course",
    "Graphic Design",
    "  Web Development ",
    "SEO Training",
    "Data Science",
    "Machine Learning",
    "Python Programming",
    "  Digital Marketing",
    "Graphic Design ",
    "Artificial Intelligence",
    "Content Writing",
    "Social Media Marketing",
    "Email Marketing",
    "Online Business",
    "Website Design",
    "App Development",
    "Search Engine Optimization",
    "Learn Python Online",
    "Web Design Course",
    "Data Analytics",
    "Computer Programming"
]

# Make total 50 keywords
keywords = messy_keywords + messy_keywords

# Clean keywords
cleaned_keywords = []

for keyword in keywords:
    keyword = keyword.strip().lower()

    if keyword not in cleaned_keywords:
        cleaned_keywords.append(keyword)

# Sort alphabetically
cleaned_keywords.sort()

# Count removed keywords
removed = len(keywords) - len(cleaned_keywords)

print("Cleaned Keywords:")
print(cleaned_keywords)

print("Total Keywords:", len(keywords))
print("Clean Keywords:", len(cleaned_keywords))
print("Keywords Removed:", removed)