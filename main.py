def changedue(x,y):
    if x>y:
        print(f"you are ${x-y} short of sufficing the bill")
    elif x==y:
        print("you have paid the bill")
    else:
        print(f"you need ${y-x} of change.")






bill=float(input("enter bill amount($AUD): "))
paid=float(input("enter money you have paid($AUD): "))


changedue(bill,paid)