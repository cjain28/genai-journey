def valid_palindrome(sstr):
        left, right = 0, len(sstr) - 1
        while left < right:
                if not sstr[left].lower().isalnum():
                        left += 1
                        continue
                elif not sstr[right].lower().isalnum():
                        right -= 1
                        continue
                elif sstr[left].lower() == sstr[right].lower():
                        left += 1
                        right -= 1
                        continue
                else:
                        return False
        return True

s1 = "A man, a plan, a canal: Panama"
s2 = "race a car"

print(valid_palindrome(s1))
print(valid_palindrome(s2))