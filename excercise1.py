#Given is the deformation x

#(i) Compute the Jacobi determinant of the mapping x = x(a,t) and formulate
#the reverse equation a = a(x, t) Done.
#(ii) Determine de displacements and velocity components in Eulerian and Lagrangian descriptions
# (iii) Compute the corresponding Green-Lagrange and Green-Cauchy strain tensors.

from sympy import *
from jacobian import *
import plotDefs as plots
import numpy as np


x, a = symbols('x, a',cls=Function)
a1, a2, a3, x1, x2, x3, t = symbols('a1, a2, a3, x1, x2, x3, t')

x = Matrix([a1/4, E**t*(a2+a3)+E**(-t)*(a2-a3), E**t*(a2+a3)-E**(-t)*(a2-a3)])
a = Matrix([a1, a2, a3])


plots.plotPoints3D(x, a, 0.5)
plots.plotIsoSurface3D(x, a, 0, {"a1": np.linspace(-5,5, 20)})
plots.plotExtSurfaces3D(x,a, 0)
plots.plotSequence3D(x,a, 2, 40, "simulation1_0_to_2")
plots.makeGif("simulation1_0_to_2")


xE = Matrix([x1, x2 ,x3])
aE = Matrix([4*x1,1/4*((E**(t)+E**(-t))*x2-(E**(t)-E**(-t))*x3), 1/4*((E**(t)-E**(-t))*x2+(E**(t)+E**(-t))*x3)])



pprint(Matrix(jacobianMatrix(x,a)))
print("\n \n")
pprint(simplify(jacobiDet(x,a)))

##Displacements 
ua = x - a
pprint(simplify(ua))


print("\n \n")
uE = aE - xE
pprint(factor(uE))