from RationalNo import RationalNo

def run():
        a = RationalNo(1, 2)   # 1/2
        b = RationalNo(3, 4)   # 3/4

        print("The sum of", a, "and", b, "is", a+b)
        print("The difference between", a, "and", b, "is", b-a)
        print(f"The Greatest Common Divisor of {a.num}/{a.den} is:", a.GCD(1,2))
        print(f"The Least Common Multiple of {b.num}/{b.den} is:", b.LCM(3, 4))