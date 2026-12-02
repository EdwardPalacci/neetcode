class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        answer = ""
        while word1 != "" and word2 != "":
            answer = answer + word1[0] + word2[0]
            word1 = word1[1:]
            word2 = word2[1:]
        
        if word1 != "":
            answer = answer + word1
            return answer
        elif word2 != "":
            answer = answer + word2
            return answer
        else:
            return answer

