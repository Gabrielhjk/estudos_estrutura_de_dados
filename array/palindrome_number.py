# verifica se o numero tem o mesmo formato invertido 
# ex: 121 invertido continua sendo 121
# essa solucao teve conversao do int para string 

class Solution(object):
    def isPalindrome(self, x):
        convertion_number = str(x)
        reverse_number = convertion_number[::-1]
        if '-' in reverse_number or x != int(reverse_number):
            return False
        else:
            return True

res = Solution()
result = res.isPalindrome(121)
print(result)
