# 23. Write a program which can detect if the alaphabet is vowel or consonant.
alp = str(input("Enter an alphabet: "))

if (alp>='A' and alp<='Z') or (alp>='a' and alp<='z'):
    if alp in ['a','e','i','o','u','A','E','I','O','U']:
        print("It is a vowel")
    else:
        print("It is a consonant")
else:
    print("It is not an alphabet")

# alp = str(input("Enter an alphabet: "))

# if (alp>='A' and alp<='Z') or (alp>='a' and alp<='z'):
#     if alp=='a' or alp=='e' or alp=='i' or alp=='o' or alp=='u':
#         print("It is a vowel")
#     elif alp=='A' or alp=='E' or alp=='I' or alp=='O' or alp=='U':
#         print("It is a vowel")
#     else:
#         print("It is a consonant")
# else:
#     print("It is not an alphabet")