"""
Question 2: (2 marks)

Write a program to remove all consecutive duplicate characters from a chatbot message.

Requirements:
- Case-sensitive
- Only remove consecutive duplicates (not all duplicates)

Input: A string containing chatbot text.
Desired Output: A cleaned string.

Example:
Input: "heyyy!!! I loooove NLP"
Output: "hey! I love NLP"
"""

import re

def remove_duplicates(text):
    # (.) bắt 1 ký tự bất kỳ, \1+ tìm ký tự đó lặp lại liên tiếp, thay bằng đúng 1 ký tự \1
    return re.sub(r'(.)\1+', r'\1', text)

if __name__ == "__main__":
    text = "heyyy!!! I loooove NLP"
    result = remove_duplicates(text)
    print(result)    