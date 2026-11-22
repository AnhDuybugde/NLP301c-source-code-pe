"""
Question 1: (2 marks)
Write a program to count how many words in a customer feedback contain all lowercase letters only.

Input: A string containing the text. A string containing feedback text.
Desired Output: An integer representing the number of words written entirely in lowercase.

Example:
Input: "This product is amazing and works Perfectly."
Output: 5
"""

def count_lower(feedback):
    lower_count = 0
    token = feedback.split()
    for i in range(len(token)):
        if token[i] == token[i].lower():
            lower_count += 1
    return lower_count

    # words = re.findall(r'\b[a-z]+\b', feedback)
    # return len(words)

if __name__ == "__main__":
    feedback = "This product is amazing and works Perfectly."
    result = count_lower(feedback)
    print("Input:", feedback)
    print("Output:", result)