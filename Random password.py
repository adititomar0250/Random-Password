import random
import string
password_len=8
charValues=string.ascii_letters+string.digits+string.punctuation

#by list comprehension

# a="".join(random.choice(charValues) for i in range(password_len))
# print(a)


password=""
for i in range(password_len):
    password+=random.choice(charValues)

print("Your random password is :",password)
