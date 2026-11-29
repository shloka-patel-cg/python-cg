# # Q.1
# def sum_even_positions(n, pos=1):
#     if n == 0:
#         return 0
#     current = (n % 10) if pos % 2 == 0 else 0
#     return current + sum_even_positions(n // 10, pos + 1)


# print(sum_even_positions(583246))  # Output: 12

# Q.2
# def reverse_number(n: int, rev: int = 0) -> int:
#     if n == 0:
#         return rev
#     return reverse_number(n // 10, rev * 10 + (n % 10))


# # Example usage
# print(reverse_number(4827))  # 7284

# Q.3
# def is_palindrome(word: str) -> bool:
#     def last_index(idx: int) -> int:
#         try:
#             _ = word[idx]
#             return last_index(idx + 1)
#         except IndexError:
#             return idx - 1

#     def check(left: int, right: int) -> bool:
#         if left >= right:
#             return True
#         if word[left] != word[right]:
#             return False
#         return check(left + 1, right - 1)

#     end = last_index(0)
#     if end < 0:
#         return True
#     return check(0, end)


# # Example usage
# print(is_palindrome("level"))  # True

# Q.4
# def count_char(s: str, target: str, idx: int = 0) -> int:
#     try:
#         ch = s[idx]
#     except IndexError:
#         return 0
#     match = 1 if ch == target else 0
#     return match + count_char(s, target, idx + 1)


# # Example usage
# print(count_char("programming", "m"))  # 2

# Q.5
# def gcd(a: int, b: int) -> int:
#     if b == 0:
#         return a
#     return gcd(b, a % b)


# # Example usage
# print(gcd(48, 18))  # 6

# Q.6
# def is_prime(n: int, d: int = 2) -> bool:
#     if n <= 1:
#         return False
#     if d * d > n:
#         return True
#     if n % d == 0:
#         return False
#     return is_prime(n, d + 1)


# # Example usage
# print(is_prime(29))  # True

# Q.7
# def remove_char(s: str, target: str, idx: int = 0) -> str:
#     try:
#         ch = s[idx]
#     except IndexError:
#         return ""
#     kept = "" if ch == target else ch
#     return kept + remove_char(s, target, idx + 1)


# # Example usage
# print(remove_char("mississippi", "s"))  # miippi

# Q.8
# def to_binary(n: int) -> str:
#     if n == 0:
#         return "0"
#     if n == 1:
#         return "1"
#     return to_binary(n // 2) + str(n % 2)


# # Example usage
# print(to_binary(13))  # 1101

# Q.9
# def is_all_digits(s: str, idx: int = 0) -> bool:
#     try:
#         ch = s[idx]
#     except IndexError:
#         return True
#     if ch not in "0123456789":
#         return False
#     return is_all_digits(s, idx + 1)


# # Example usage
# print(is_all_digits("50291"))  # True

# Q.10
# def digital_root(n: int) -> int:
#     def digit_sum(x: int) -> int:
#         if x == 0:
#             return 0
#         return (x % 10) + digit_sum(x // 10)

#     if n < 10:
#         return n
#     return digital_root(digit_sum(n))


# # Example usage
# print(digital_root(9875))  # 2
