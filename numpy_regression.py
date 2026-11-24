from matrix import powers
from numpy import loadtxt, transpose, matmul, array, linspace
from numpy.linalg import inv as invert
import sys
import matplotlib.pyplot as plt

if len(sys.argv) != 3:
    print("Error: Invalid format")
    print("Usage: python3 numpy_regression.py <filename> <degree>")
    sys.exit()

filename = sys.argv[1]
n = int(sys.argv[2])
M = loadtxt(f"{filename}")
XY = transpose(M)

X = XY[0]
Y= XY[1]

Xp  = array(powers(X,0,n))
Yp  = array(powers(Y,1,1))
Xpt = Xp.transpose()

a = matmul(invert(matmul(Xpt,Xp)),matmul(Xpt,Yp))
a = a[:,0]
print(a)

def poly(a,x):
    Y2 = []
    for j in x:
        c = 0
        for i in range(len(a)):
            c = c + (a[i]*(j**i))
        Y2.append(c)
    return Y2
X2 = linspace(X[0],X[-1],100)
Y2 = poly(a,X2)
plt.plot(X,Y, "ro")
plt.plot(X2,Y2)
plt.show()