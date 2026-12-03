class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        answer = ""
        while digits != []:
            digit = str(digits[0])
            answer = answer + digit
            digits = digits[1:]
        answer = int(answer)
        answer += 1
        answer = str(answer)
        new_arr = []
        while answer != "":
            digit = int(answer[0])
            new_arr.append(digit)
            answer = answer[1:]
        return new_arr