import string as s
import random as r


lower=s.printable
upper=r.choices(lower,k=8)

print("your generated password:",end=" ")

print("".join(upper))
