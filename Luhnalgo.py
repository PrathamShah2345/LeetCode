def luhn_check(number):
    digits = []
    for d in str(number):
        digits.append(int(d))
    
    total = 0
    rev_digits = digits[::-1]
    
    for i in range(len(rev_digits)):
        d = rev_digits[i]
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    
    return total % 10 == 0


# Driver code
nums = ["4532015112830366", "4485275742308327", "1234567812345670", "1234567812345678"]

for n in nums:
    print(n, "->", "Valid" if luhn_check(n) else "Invalid")
