a=input("what is the largest planet in our solar system?")
b=0
if a.lower()=="jupiter":
    print("correct answer")
    b+=1
else:
    print("wrong answer")
a=input("what is the smallest planet in our solar system?")
if a.lower()=="mars":
    print("correct answer")
    b+=1
else:
    print("wrong answer")
a=input("what is the blue planet in our solar system?")
if a.lower()=="earth":
    print("correct answer")
    b+=1
else:
    print("wrong answer")

print(b,"is your final score")