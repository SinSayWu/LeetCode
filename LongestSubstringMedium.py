class Solution:
    def main(self, s: str) -> int:
        N = len(s)
        if N == 0:
            return 0
        left, right = 1, N
        while right - left > 5:
            mid = int((left + right)//2)
            if self.checkNum(mid, s):
                left = mid - 1
            else:
                right = mid + 1
        for i in range(right, left - 1, -1):
            if self.checkNum(i, s):
                return i
        return 1
    def checkNum(self, num, s):
        substr = set(s[:num])
        i = num
        while len(substr) < num and i <= len(s):
            substr = set(s[i - num: i])
            if len(substr) == num:
                return True
            i += 1
        if len(substr) == num:
            return True
        return False