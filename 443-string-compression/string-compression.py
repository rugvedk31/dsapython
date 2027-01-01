class Solution:
    def compress(self, chars: list[str]) -> int:
        i = j = 0
        n = len(chars)

        while i < n:
            char = chars[i]
            count = 0

            while i < n and char == chars[i]:
                i+=1
                count+=1
            chars[j] =char
            j+=1

            if count > 1:
                for digit in str(count):
                    chars[j] = digit
                    j+=1
        return j
            
            

