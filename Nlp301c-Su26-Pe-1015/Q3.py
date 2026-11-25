"""
Question 3: (3 marks)

Write a program that counts how many words have each length. 
Ignore punctuation and display the result in ascending order of word length.
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: A string
Desired Output: A dictionary / list

Example:
Input: "AI makes language processing easier"
Output: {2: 1, 4: 1, 5: 1, 8: 1, 10: 1}
"""
import re

def count_word_lengths(text):
    # 1. Bỏ dấu câu bằng regex (chỉ giữ lại ký tự chữ, số và khoảng trắng)
    cleaned_text = re.sub(r'[^\w\s]', '', text)
    
    # 2. Tách từ theo khoảng trắng
    words = cleaned_text.split()
    
    # 3. Đếm số lượng từ cho từng độ dài
    length_counts = {}
    for word in words:
        length = len(word)
        length_counts[length] = length_counts.get(length, 0) + 1
        
    # 4. Sắp xếp kết quả theo thứ tự tăng dần của độ dài từ (key)
    sorted_result = dict(sorted(length_counts.items()))

    return sorted_result

if __name__ == "__main__":
    sample_input = "AI makes language processing easier"
    result = count_word_lengths(sample_input)
    print("Input:", sample_input)
    print("Output:", result)
