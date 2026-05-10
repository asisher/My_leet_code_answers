class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp_x = x
        if temp_x < 0:
            return False
        if temp_x != 0 and temp_x % 10 == 0:
            return False
        reverse_num = 0
        while temp_x > 0:
            reverse_num = reverse_num * 10 + temp_x % 10
            temp_x = temp_x // 10
        return reverse_num == x

            