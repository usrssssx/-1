import os

my_secret = os.environ["GLUSHCHENKO"]
print(my_secret)

my_secret1 = os.environ["GLUSHCHENKO1"]
print(my_secret1)

my_secret2 = os.environ["GLUSHCHENKO2"]
print(my_secret2)

# 8 вариант
from sympy import symbols

T, C, L = symbols("T C L")

params = {C: 90000, T: 10, L: 0}
am_expr = (C - L) / T

am_value = float(am_expr.subs(params))  # Что это означает?
C_ost = float(params[C])

Am_lst = []
C_ost_lst = []

for _ in range(int(params[T])):
    C_ost -= am_value
    Am_lst.append(round(am_value, 2))
    C_ost_lst.append(round(C_ost, 2))

print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)

# 2

Aj = 0
C_ost = 90000
k = 2
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(10):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 100000, T: 10, k: 2})
    Am_lst_2.append(round(Am.subs({C: 100000, T: 10, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print(Am_lst_2)
print(C_ost_lst_2)
