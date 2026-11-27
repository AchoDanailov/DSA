class Solution:
    def _is_alphanumeric(self, ch: str) -> bool:
        is_alphanumeric: bool = ord(ch) >= 48 and ord(ch) <= 57 or ord(ch) >= 65 and ord(ch) <= 90 or ord(ch) >= 97 and ord(ch) <= 122
        return is_alphanumeric
    
    def _ensure_lower_if_letter(self, ch: str) -> str:
        if str.isdigit(ch) is False and str.islower(ch) is False:
            return ch.lower()
        else:
            return ch

    def isPalindrome(self, s: str) -> bool:
        if len(s) <= 1:
            return True

        is_palindrome: bool = True

        forward_index: int = 0
        backward_index: int = len(s) - 1

        while forward_index < backward_index:
            while forward_index < len(s) and self._is_alphanumeric(s[forward_index]) is False:
                forward_index += 1
            
            while backward_index > -1 and self._is_alphanumeric(s[backward_index]) is False:
                backward_index -= 1
            
            if forward_index >= len(s) and backward_index <= -1:
                is_palindrome = True
                break

            if self._ensure_lower_if_letter(s[forward_index]) != self._ensure_lower_if_letter(s[backward_index]):
                is_palindrome = False
                break

            forward_index += 1
            backward_index -= 1

        return is_palindrome

# ---

s: str = "A man, a plan, a canal: Panama"
# s: str = "race a car"
# s: str = " "
# s: str = "a"

res: bool = Solution().isPalindrome(s)
print(res)
