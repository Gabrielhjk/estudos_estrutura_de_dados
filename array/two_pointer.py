class Solution:
    def reverseWords(word):
        res = ''
        l, r = 0, 0

        while r < len(word):
            if r != ' ':
                r += 1
            else:
                res += word[l:r+1][::-1]
                r += 1
                l = r

        res += ' '
        res += word[l:r + 2][::-1]
        return res[1:]

result = Solution()

n = Solution.reverseWords('rac tar')
print(n)