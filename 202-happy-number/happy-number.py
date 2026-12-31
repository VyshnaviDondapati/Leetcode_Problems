class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            # sum of squares of a num logic
            total = 0
            while n > 0:
                digit = n % 10
                total += digit ** 2
                n //= 10
            n = total # replace number with calculated sum
        return True

        
        