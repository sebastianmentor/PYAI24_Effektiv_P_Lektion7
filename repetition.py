L1 = [i for i in range(20_000_000)]

L1_even = (n for n in L1 if n % 23 == 0)
print("Jämn lista klar")

L1_odd = filter(lambda x: False if x % 23 != 0 else True, L1)
print("Udda lista klar")

print(L1_even)
print(next(L1_even))
print(next(L1_even))
print(L1_odd)
print(next(L1_odd))
print(next(L1_odd))