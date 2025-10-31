# to find number of consonent no. of vovels no.of special charecters no.of words and sum of digits givin in a string enter a number 
import string
s="it is a python class! and we have 21 boys and 15 girls."
#words=13
#vovels=12
#consonents=25
#special Characters=2
#sum of digits=9

words=1
vovels=0
consonents=0
special_Characters=0
sum_of_digits=0

for i in s:
    if i.isalpha():
        if i in 'AEIOUaeiou':
            vovels+=1
        else:
            consonents+=1
    elif i.isnumeric():
        sum_of_digits+=int(i)
    elif i.isspace():
        words+=1
    else:
        special_Characters+=1
print(vovels,words,consonents,special_Characters,sum_of_digits)
print(string.punctuation)