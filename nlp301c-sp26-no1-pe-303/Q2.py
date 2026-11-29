"""
Question 2: (2 marks)

Write a program that extracts all unique usernames mentioned in a chat message.
Rules:
- A username starts with @
- Only letters and digits are allowed after @
- The returned usernames should not include the @ symbol
- Preserve the order of appearance
- Do not include duplicates

Input: A string containing chat messages.
Desired Output: A list of usernames.

Example:
Input:"Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
Output:['alice', 'bob']
"""

import re

def extract_name(text):
    pattern = r'(?<=\@)[a-zA-Z0-9]+'
    names = re.findall(pattern, text)

    unique_name = []
    for name in names:
        if name not in unique_name:
            unique_name.append(name)

    return unique_name 

if __name__ == "__main__":
    text = "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
    result = extract_name(text)
    print(result)     