class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 0
        for i in range(len(digits) - 1, -1, -1):
            if i == len(digits) - 1:
                if digits[i] == 9:
                    digits[i] = 0
                    carry = 1
                else:
                    digits[i] += 1
            else:
                if carry == 1:
                    if digits[i] == 9:
                        digits[i] = 0
                        carry = 1
                    else:
                        digits[i] += 1
        
        if carry == 1:
            return [1] + digits
        else:
            return digits