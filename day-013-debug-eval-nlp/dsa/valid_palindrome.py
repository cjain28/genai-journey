def valid_palindrome(str123):
        i, j = 0, len(str123) - 1
        while i < j:
                if not str123[i].isalnum():
                        i += 1
                        continue
                elif not str123[j].isalnum():
                        j -= 1
                        continue
                elif str123[i].lower() != str123[j].lower():
                        return False
                else:
                        i += 1
                        j -= 1
        return True

str1 = "A man, a plan, a canal: Panama"
str2 = "race a car"
str3 = " "

print(valid_palindrome(str1))
print(valid_palindrome(str2))
print(valid_palindrome(str3))