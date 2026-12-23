import math
class Solution:
    def hammingWeight(self, n: int) -> int:
        num_bits = math.ceil(math.log2(abs(n)))

        ones = 0
        for i in range(num_bits):
            if n & (1 << i):
                ones += 1
        
        return ones