class Solution:
    def checkDistances(self, s: str, distance: list[int]) -> bool:
        seen = {}
        for index, ch in enumerate(s):
            if ch not in seen:
                seen[ch] = index
            else:
                if index - seen[ch] - 1 != distance[ord(ch) - ord('a')]:
                    return False
        return True
