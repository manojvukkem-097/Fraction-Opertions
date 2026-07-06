class fraction:
    def __init__(self,n,d):
        if(d==0):
            raise ValueError("Denominator cannot be zero")
        if(d<0):
            n=-n
            d=-d
        commonfactor=self.gcd(n,d)
        self.num=n//commonfactor
        self.den=d//commonfactor
    def gcd(self,x,y):
        while(y!=0):
            x,y=y,x%y
        return abs(x)
    def lcm(self,x,y):
        return (x*y)//self.gcd(x,y)
    def __str__(self):
        if(self.den==1):
            return str(self.num)
        return "{}/{}".format(self.num,self.den)
    def __add__(self,x):
        tempd=self.lcm(self.den,x.den)
        tempn=((tempd//self.den)*self.num)+((tempd//x.den)*x.num)
        return fraction(tempn,tempd)
    def __sub__(self,x):
        tempd=self.lcm(self.den,x.den)
        tempn=((tempd//self.den)*self.num)-((tempd//x.den)*x.num)
        return fraction(tempn,tempd)
    def __mul__(self,x):
        tempd=self.den*x.den
        tempn=self.num*x.num
        return fraction(tempn,tempd)
    def __truediv__(self,x):
        if(x.num==0):
            raise ZeroDivisionError("cannot divide by zero")
        tempd=self.den*x.num
        tempn=self.num*x.den
        return fraction(tempn,tempd)
while(True):
    choice=int(input("1.addition\n2.subtraction\n3.multiplication\n4.division\n5.exit\nenter your choice")) 
    if(choice==5):
        break
    else:
        n1=int(input("enter numerator of first fraction"))
        d1=int(input("enter denominator of first fraction"))
        n2=int(input("enter numerator of second fraction"))
        d2=int(input("enter denominator of second fraction"))
        if(choice==1):
            f1=fraction(n1,d1)
            f2=fraction(n2,d2)
            print("sum of fractions is",f1+f2)
        elif(choice==2):
            f1=fraction(n1,d1)
            f2=fraction(n2,d2)
            print("sum of fractions is",f1-f2)
        elif(choice==3):
            f1=fraction(n1,d1)
            f2=fraction(n2,d2)
            print("sum of fractions is",f1*f2)
        elif(choice==4):
            f1=fraction(n1,d1)
            f2=fraction(n2,d2)
            print("sum of fractions is",f1/f2)