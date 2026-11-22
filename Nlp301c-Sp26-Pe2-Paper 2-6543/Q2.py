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

def remove_duplicate(chatbot_text):
    return ''.join(re.sub(r'(.)\1+', r'\1', chatbot_text))

if __name__ == "__main__":
    chatbot_text = "heyyy!!! I loooove NLP"
    result = remove_duplicate(chatbot_text)
    print("Input:", chatbot_text)
    print("Output:", result)