class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = s.replace(" ", "")
        text = "".join(char for char in text if char.isalnum()).lower()
        print(s)
        print(text)

        left = 0
        right = len(text) - 1
        
        while left <= right:
            if text[left] == text[right]:
                left += 1
                right -= 1
            else:
                return False

        return True