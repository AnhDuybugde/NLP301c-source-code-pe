"""
Question 4: (3 marks)

Write a program that determines whether a string is a valid IPv4 address. 
Every address must contain exactly four integer parts, each between 0 and 255.
Requirements: Implement the solution as a function and demonstrate it using the sample input

Input: A string containing text.
Desired Output: Return True if there is a valid IPv4 address, otherwise False.

Example:
Input: "192.168.1.25"
Output: True
"""

def is_valid_ipv4(ip_string):
    parts = ip_string.split(".")
    
    # 1. Bắt buộc phải có đúng 4 phần
    if len(parts) != 4:
        return False
        
    for part in parts:
        # 2. Phải là số nguyên (không chứa chữ cái, không rỗng, không âm)
        if not part.isdigit():
            return False
            
        # 3. Giá trị phải nằm từ 0 đến 255
        num = int(part)
        if num < 0 or num > 255:
            return False
            
        # 4. Tránh số có số 0 vô nghĩa ở đầu (ví dụ "01", "002" là không hợp lệ, chỉ chấp nhận "0")
        if len(part) > 1 and part.startswith('0'):
            return False

    return True
if __name__ == "__main__":
    sample_input = "192.168.1.25"
    result = is_valid_ipv4(sample_input)
    print("Input:", sample_input)
    print("Output:", result)
