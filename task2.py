from collections import deque


def is_palindrome(text: str) -> bool:
    """Check if the given string is a palindrome.

    The function ignores case and non-alphanumeric characters.
    """
    filtered = [ch.lower() for ch in text if ch.isalnum()]
    chars = deque(filtered)

    while len(chars) > 1:
        left = chars.popleft()
        right = chars.pop()
        if left != right:
            return False

    return True


def main() -> None:
    user_input = input("Enter a string to check: ")
    if is_palindrome(user_input):
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


if __name__ == "__main__":
    main()
