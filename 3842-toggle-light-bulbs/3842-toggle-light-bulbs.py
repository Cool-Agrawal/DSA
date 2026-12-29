class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a = set()
        for i in bulbs:
            if i in a:
                a.remove(i)
            else:
                a.add(i)
        return sorted(a)
