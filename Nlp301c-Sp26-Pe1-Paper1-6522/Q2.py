""""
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
Input:
"Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
Output:
['alice', 'bob']
"""

import re

def extract_usernames(chat_message):
    username = re.findall(r'@([a-zA-Z0-9]+)', chat_message)
    unique_usernames = set()
    for name in username:
        unique_usernames.add(name)
    return list(unique_usernames)

if __name__ == "__main__":
    chat_message = "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
    usernames = extract_usernames(chat_message)
    print(usernames)  # Output: ['alice', 'bob']    