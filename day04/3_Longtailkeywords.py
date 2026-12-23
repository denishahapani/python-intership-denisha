# Cleaned keywords list

cleaned_keywords = [
    "python course",
    "web development",
    "seo training",
    "digital marketing",
    "graphic design",
    "data science",
    "machine learning",
    "python programming",
    "artificial intelligence",
    "content writing",
    "social media marketing",
    "email marketing",
    "online business",
    "website design",
    "app development",
    "search engine optimization",
    "learn python online",
    "web design course",
    "data analytics",
    "computer programming"
]

# Longest keyword
longest_keyword = max(cleaned_keywords, key=len)
print("Longest Keyword:", longest_keyword)

# Shortest keyword
shortest_keyword = min(cleaned_keywords, key=len)
print("Shortest Keyword:", shortest_keyword)

# Long-tail keywords
long_tail = []

for keyword in cleaned_keywords:
    if len(keyword.split()) > 3:
        long_tail.append(keyword)

print("Long-Tail Keywords:", long_tail)