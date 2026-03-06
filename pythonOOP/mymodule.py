name=("Bob")

def hello():
    print("hello", name)

def add_three_nums(a,b,c):
    if a!=0 and b!=0 and c!=0:
        return a+b+c
    else:
        return ("some is zero")
print(add_three_nums(1,2,1))
hello()