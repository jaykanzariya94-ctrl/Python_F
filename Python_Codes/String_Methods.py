#String Methodsss
# Split Method
s="This is Python"
print(s.split("i"))
print(s.split("is"))
print()
print()

# Join Method
s1=","
s2="1234"
print(s1.join(s2))
print("hellow".join("python"))
print(" ".join(["this","is","python"]))
print("ABC".join(["x","y","z"]))
print()

# Strip Method
s3="   This is Python   "
print(s3.strip())
print(s3.rstrip())
print(s3.lstrip())
print()


s="This is Python"
print(s.strip("Th"))
print(s.strip("hTno"))

s4="this is Pythonononono"
print(s.strip("no"))
print()

#replace
s="This is Python"
print(s.replace("is","!$"))
print(s.replace("ist","xyz"))
print(s.replace("Python","java"))
print()

#translate()
#maketrans()

s="This is Python"
new=s.maketrans("his","529")
print(new)
print(s.translate(new))
print()

import string
s="it is ? a [r]ainy! wea?ther"
new =s.maketrans("","",string.punctuation)
print(new)
print(s.translate(new))