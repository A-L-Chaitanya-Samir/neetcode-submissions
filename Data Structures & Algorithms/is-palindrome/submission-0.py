class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = "".join(char for char in s if char.isalnum()).lower()
        clean_array = list(clean_text)
        left = 0
        right = len(clean_array)-1

        while right  > left :
            if clean_array[right]==clean_array[left]:
                left += 1
                right -=1
            else :
                return False
        return True