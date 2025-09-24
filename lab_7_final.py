
def genarateTAC(expr):
    lhs,rhs= expr.split('=')
    lhs=lhs.strip()
    rhs=rhs.strip()

# a+b*c

    T=[]
    parts=rhs.split()
    a ,op1, b ,op2, c = parts

    T.append(f"t1 = {b} {op2} {c}")
    T.append(f"t2 = {a} {op1} t1")
    T.append(f" {lhs} = t1")

    return T







expr="z=x + y * w"

tac=genarateTAC(expr)

for t in tac:
    print(t)