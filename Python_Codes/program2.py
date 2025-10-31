# Implement Ceaser Cipher cryptography(Shift Key)
s=str(input("Entet The String: "))
key=int(input("Enter the key: "))
s1=""
for i in s:
   if i.islower():
      
        if ord(i)+key>ord('z'):

             s1+=chr(ord(i)+key-26)
        else:
         s1+=chr(ord(i)+key)

    elif i.isupper():
      if ord(i)+key>ord('Z'):
         s1+=chr(ord(i)+key-26)
         

      