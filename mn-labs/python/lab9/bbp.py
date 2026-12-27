from decimal import Decimal, getcontext

def clac(n=20):
	getcontext().prec=30
	pi = Decimal(0)
	for i in range(n):
		part = (Decimal(4) / (8*i+1) - Decimal(2)/(8*i+4)
			- Decimal(1)/(8*i+5) - Decimal(1)/(8*i+6)
		pi += part / Decimal(16) ** i
    	return pi.quantize(Decimal("1.00000000000000000000"))

if __name__ == "__main__":
	print(pi())
