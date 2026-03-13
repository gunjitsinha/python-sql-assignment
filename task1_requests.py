import requests
import pandas as pd

# API endpoint
url = "https://jsonplaceholder.typicode.com/posts"

# Fetch data
response = requests.get(url)
data = response.json()

# Convert to DataFrame
df = pd.DataFrame(data)

# b) Fetch all posts and print them
print("First 5 Posts:\n")
print(df.head())

# c) Count distinct number of users
distinct_users = df["userId"].nunique()
print("\nDistinct Users:", distinct_users)

# d) Which user has the highest number of posts?
user_post_counts = df["userId"].value_counts()
top_user = user_post_counts.idxmax()
top_user_posts = user_post_counts.max()

print("\nUser with highest number of posts:")
print(f"User {top_user} with {top_user_posts} posts")

# e) Average word length of post title
def avg_word_length(title):
    words = title.split()
    lengths = [len(word) for word in words]
    return sum(lengths) / len(lengths)

df["avg_word_len_title"] = df["title"].apply(avg_word_length)

overall_avg_word_len = df["avg_word_len_title"].mean()

print("\nAverage word length of post titles:", round(overall_avg_word_len, 2))