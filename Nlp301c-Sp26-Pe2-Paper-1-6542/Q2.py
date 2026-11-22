"""
Question 2: (2 marks)
Write a program to compute the number of unique bigrams (two-word sequences) in a product description.

Input: A string containing a product description.
Desired Output: An integer representing the number of unique bigrams.

Example:
Input: "smart phone with smart features and smart design"
Output: 7
Explanation (bigrams):
- smart phone
- phone with
- with smart
- smart features
- features and
- and smart
- smart design
-> unique = 7
"""

def count_unique_bigrams(product_description):
    # Split the product description into words
    words = product_description.split()
    
    # Create a set to store unique bigrams
    unique_bigrams = set()
    
    # Iterate through the words to form bigrams
    for i in range(len(words) - 1):
        bigram = (words[i], words[i + 1])
        unique_bigrams.add(bigram)
    
    # Return the number of unique bigrams
    return len(unique_bigrams)

if __name__ == "__main__":
    input_description = "smart phone with smart features and smart design"
    unique_bigrams_count = count_unique_bigrams(input_description)
    print("Input:", input_description)
    print("Output:", unique_bigrams_count)