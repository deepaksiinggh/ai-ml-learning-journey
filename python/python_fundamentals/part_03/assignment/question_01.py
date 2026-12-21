

from pydoc import text


def is_pelindrome(str):
    for i in range(len(str)):
        if str[i] != str[-i-1]:
            return  False
    return True

print(is_pelindrome("madam"))
