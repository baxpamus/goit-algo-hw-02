from collections import deque

word = list(input('Type any word: ').strip().lower())


def check_palindrome(word):
    queue = deque()
    for letter in word:
        if letter != " ":
            queue.append(letter)
    while len(queue)>1:
        left_letter = queue.popleft()
        right_letter = queue.pop()
        if left_letter == right_letter:
            print(f'Left letter = right letter: {left_letter} = {right_letter}')
        else:
            print(f'It\'s not a palindrome!')
            return False
    print("It's a palindrome!")
    return True

check_palindrome(word)