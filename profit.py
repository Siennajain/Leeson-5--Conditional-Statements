cp= int(input("pls give Cost price "))
sp= int(input("pls give selling price "))
hi= sp-cp
if sp<cp:
    print("u r in loss of", cp-sp)
elif cp<sp:
    print("u r in profit of", sp-cp)
else :
    print("u r in neither in loss nor in loss")