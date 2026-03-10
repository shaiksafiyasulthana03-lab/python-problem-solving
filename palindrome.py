def is_palindrome(word):
    return word == word[::-1]
test_word = str(input("enter a word:"))
if is_palindrome(test_word):
    print(f"'{test_word}' is a palindrome: True")
else:
    print(f"'{test_word}' is a palindrome: False")
