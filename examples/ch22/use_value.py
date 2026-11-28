a = Value(2.0)
b = Value(3.0)

L = (a * b + a) ** 2
L.backward()

print("L =", L.data)
print("dL/da =", a.gradient)
print("dL/db =", b.gradient)
