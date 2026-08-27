# print("--İstənilən ədədin palindrom olub-olmamasını yoxlayan proqram---")

# number = input("Ədədi daxil edin: ")

# i = 0
# j = len(number) - 1
# is_palindrome = True

# while i < j:
#     if number[i] != number[j]:
#         is_palindrome = False
#         break
#     i += 1
#     j -= 1

# if is_palindrome:
#     print("yes")
# else:
#     print("no")

###############################################################

# print("----Rəqəmi sağa sürüşdürən proqram----")

# number = input("Rəqəmi daxil edin: ")
# shift = int(input("Neçə ədəd sürüşdürüləcək: "))

# left_part = ""
# i = 0
# while i < shift:
#     left_part += number[i]
#     i += 1

# right_part = ""
# j = shift
# while j < len(number):
#     right_part += number[j]
#     j += 1

# result = right_part + left_part
# print(result)

################################################################

# print("----1-100 arasındakı bütün sadə ədədləri çıxaran proqram----")

# number = 2

# while number <= 100:
#     is_prime = True
#     divisor = 2

#     while divisor < number:
#         if number % divisor == 0:
#             is_prime = False
#             break
#         divisor += 1

#     if is_prime:
#         print(number)

#     number += 1