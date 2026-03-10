from sympy import *
from matrizJacobiana import *


x, a = symbols('x, a',cls=Function)
a1, a2, a3, x1, x2, x3, t = symbols('a1, a2, a3, x1, x2, x3, t')

x = [a1/4, E**t*(a2+a3)+E**(-t)*(a2-a3), E**t*(a2+a3)-E**(-t)*(a2-a3)]
a = [a1, a2, a3]


pprint(jacobianMatrix(x,a))
print("\n \n")
pprint(simplify(jacobiDet(x,a)))