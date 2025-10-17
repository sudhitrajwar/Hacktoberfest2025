class Solution:
    def kMirror(self, k: int, n: int) -> int:
        def is_palindrome(s: str) -> bool:
            return s == s[::-1]
        
        def to_base(num: int, base: int) -> str:
            res = ""
            while num > 0:
                res = str(num % base) + res
                num //= base
            return res
        
        def generate_palindromes(length: int):
            """Generate palindromes of given length in base 10."""
            if length == 1:
                for i in range(1, 10):
                    yield i
                return
            
            half = (length + 1) // 2
            start = 10 ** (half - 1)
            end = 10 ** half
            
            for first_half in range(start, end):
                s = str(first_half)
                if length % 2 == 0:
                    yield int(s + s[::-1])
                else:
                    yield int(s + s[-2::-1])
        
        ans = 0
        found = 0
        length = 1
        
        # Keep generating palindromes until we find n k-mirror numbers
        while found < n:
            for num in generate_palindromes(length):
                if is_palindrome(to_base(num, k)):
                    ans += num
                    found += 1
                    if found == n:
                        return ans
            length += 1
        
        return ans
