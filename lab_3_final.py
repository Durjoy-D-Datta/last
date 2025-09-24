def parseA (s ,i):
   if i<len(s) and s[i]=='a':
       i=i+1
       i=parseX(s,i)
       if i<len(s) and s[i]=='d':
         return i+1
   return -1


def parseX (s,i):
   if i<len(s) and s[i] in ['b','c']:
      return parseX(s,i+1)
   return i





def parse(s) : 
   i=parseA(s,0)
   return  i==len(s)



while (True):
    user=input("Enter the exprexsion : ")
    
    result=parse(user)
    if result :
     print("Accapt")
    else :
     print("reject")

