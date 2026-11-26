"""
Question 3: (3 marks)
Write a program that determines whether a tweet is spam based on word repetition.
A tweet is considered spam if any word appears more than 3 times.
Requirements:
- Ignore case
- Ignore punctuation
- Words are separated by spaces

Input: A string containing a tweet.
Desired Output:
True if the tweet is spam, otherwise False

Example:
Input: "Buy now buy now buy now buy now amazing deal"
Output: True
Input: "I love learning natural language processing"
Output: False
"""
import re

def is_spam(tweet):
    # 1. Chuyển chữ thường và dùng regex xóa dấu câu
    # [^\w\s] = bất kỳ ký tự nào KHÔNG PHẢI chữ/số và KHÔNG PHẢI khoảng trắng
    cleaned_tweet = re.sub(r'[^\w\s]', '', tweet.lower())
    
    # 2. Tách từ theo khoảng trắng
    words = cleaned_tweet.split()
    
    # 3. Đếm tần suất xuất hiện của từng từ
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
        if word_count[word] > 3:
            return True
            
    return False

if __name__ == "__main__":
    test1 = "Buy now buy now buy now buy now amazing deal"
    test2 = "I love learning natural language processing"
    print("Test 1:", is_spam(test1))  # Output: True
    print("Test 2:", is_spam(test2))  # Output: False

