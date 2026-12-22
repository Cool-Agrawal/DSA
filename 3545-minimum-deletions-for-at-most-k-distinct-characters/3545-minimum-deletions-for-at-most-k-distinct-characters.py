from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        a = Counter(s)
        if len(a) <= k:
            return 0
        freq = sorted(a.values())
        return sum(freq[:len(freq)-k])
            
