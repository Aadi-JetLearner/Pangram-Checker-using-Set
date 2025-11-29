# set1 = {"abc"}
# s = input("Please enter a sentence")
# set2 = {s}
# set3 = set2.intersection(set1)
# if str(set3) >= str(3):
#      print("This is a pangram")
# else:
#      print("This is not a pangram")
       

a  = "abcdef"

s = input("Please enter a sentence\n")
b = list(set(s))
b.sort()
print(b)

b="".join(b)
print(b)

if(b==a):
     print("this is pangram")
else:
     print("this is not pangram")