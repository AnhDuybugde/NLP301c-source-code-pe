"""
Question 4: (3 marks)

Given a list of words and a prefix.
Write a program that returns matching words alphabetically without duplicates. 
Matching must be case-insensitive.
Requirements: Implement the solution as a function and demonstrate it using the sample input.

Input: a list of words and a prefix
Desired Output: a list of words

Example:
Input: 
Words: ['apple', 'Application', 'apply', 'banana', 'apple']
Prefix: 'app'
Output: ['apple', 'Application', 'apply']
"""

import re

def filter_words_by_prefix(words, prefix):
    pattern = rf'^{re.escape(prefix)}'
    
    # Lọc các từ khớp đầu chuỗi với prefix (không phân biệt hoa/thường), dùng set bỏ trùng
    matched = {w for w in words if re.match(pattern, w, re.IGNORECASE)}
    
    # Sắp xếp theo bảng chữ cái không phân biệt hoa/thường
    return sorted(matched, key=str.lower)

if __name__ == "__main__":
    sample_words = ['apple', 'Application', 'apply', 'banana', 'apple']
    sample_prefix = "app"
    result = filter_words_by_prefix(sample_words, sample_prefix)
    print(f"Words: {sample_words}")
    print(f"Prefix: {sample_prefix}")
    print(f"Output: {result}")
