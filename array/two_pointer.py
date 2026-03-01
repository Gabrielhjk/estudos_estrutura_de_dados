class Solution:
    def reverseWord(word):
        res = ''
        l, r = 0, 0

        while r < len(word):
            if word[r] != ' ':
                r += 1
            else:
                res += word[l:r][::-1] + ' '
                r += 1
                l = r

        res += word[l:r][::-1]
        return res[::]


result = Solution()
n = Solution.reverseWord('orrac ocnarb')
print(n)
