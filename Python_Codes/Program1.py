# write a program to chek to string given by usser are balanced or not ex.String s1 and s2 are balance if all the character are s1 is present in s2 the position of character dose not matter.


s2='This is Python Code'
s1=' code python '
new1=s1.split()
new2=s2.split()
print(new1)
print(new2)
if new1>new2:
    print("This String are balance String")
else:
    print("This String are unbalance string")