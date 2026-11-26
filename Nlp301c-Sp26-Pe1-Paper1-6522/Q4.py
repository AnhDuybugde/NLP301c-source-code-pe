""""
Question 4: (3 marks)
Write a program that extracts keywords from a sentence by removing common stopwords.
Requirements:
1. Convert the text to lowercase.
2. Remove punctuation marks (.,!?).
3. Split the sentence into words.
4. Remove the following stopwords:
   ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an']
5. Return the remaining words in the order they appear.

Input: A string containing the sentence.
Desired Output: A list of keywords.

Example:
Input: "AI is transforming the world and creating opportunities in technology"
Output: ['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']
Input: "The students are working on a project in natural language processing"
Output: ['students', 'are', 'working', 'project', 'natural', 'language', 'processing']
"""

import re

def extract_keywords(sentence):
    # 1. Chuyển chữ thường
    sentence = sentence.lower()

    # 2. Xóa các dấu câu (.,!?)
    sentence = re.sub(r'[.,!?]', '', sentence)

    # 3. Tách câu thành các từ
    words = sentence.split()

    # 4 & 5. Lọc bỏ stopwords và giữ nguyên thứ tự xuất hiện
    stopwords = {'the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an'}
    remaining_words = [word for word in words if word not in stopwords]
    
    return remaining_words

if __name__ == "__main__":
   sentence1 = "AI is transforming the world and creating opportunities in technology"
   sentence2 = "The students are working on a project in natural language processing"
   
   print(extract_keywords(sentence1))  # Output: ['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']
   print(extract_keywords(sentence2))  # Output: ['students', 'are', 'working', 'project', 'natural', 'language', 'processing']
