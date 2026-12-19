class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        sent = sentence.split()
        c = 0
        for i in range(len(sent)):
            if sent[i][:len(searchWord)] == searchWord:
                return i+1

        return -1