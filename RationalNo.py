class RationalNo:
    def __init__ (self, num, den):
        if den == 0:
            raise ValueError("Demnominator cannot be zero.")
        self.num = num
        self.den = den
        
    @staticmethod
    def GCD (n, d):
        while d != 0:
            n, d = d, n % d
        return n
    
    @staticmethod
    def LCM (n, d):
        return (n * d) // RationalNo.GCD(n, d)

    def __add__ (self, other):
        new_num = self.num * other.den + self.den * other.num
        new_den = self.den * other.den
        gcd = RationalNo.GCD (new_num, new_den)
        return RationalNo (new_num // gcd, new_den // gcd)

    def __sub__ (self, other):
        new_num = self.num * other.den - self.den * other.num
        new_den = self.den * other.den
        gcd = RationalNo.GCD (new_num, new_den)
        return RationalNo (new_num // gcd, new_den // gcd)

    def __str__(self):
        return f"{self.num}/{self.den}"