import matplotlib as mp
from sympy import *
init_printing()


def leviCivitta(i, j ,k):
    if i==j or j==k or i==k:
        return 0
    if [i, j, k] in ([1, 2, 3], [2, 3, 1], [3, 1, 2]):
        return 1
    else: 
        return -1

def det(A):
    list(A)
    detSum = 0
    for i in range(1,4):
        for j in range(1,4):
            for k in range(1,4):
                detSum += leviCivitta(i, j,k)*A[i-1][0]*A[j-1][1]*A[k-1][2]
    
    return detSum



def jacobianMatrix(x,a):
    #x is vector field
    #a is variable field

    jMatrix = []
    for r in range(3):
        row =[]
        for c in range(3):
            row.append(diff(x[r], a[c]))
        
        jMatrix.append(row)
    

    return jMatrix        



def jacobiDet(A,a):
    A = jacobianMatrix(A,a)
    return det(A)



