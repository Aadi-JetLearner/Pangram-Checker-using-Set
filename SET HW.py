set1 = {"abcdefghijklmnopqrstuvwxyz"}
s = input("Please enter a sentence\n")
set2 = {s}
if set2 == set1:
    print("This is a pangram!")
else:
    print("This is not a pangram!")