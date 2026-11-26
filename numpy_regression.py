from matrix import powers #OBS inte använt glob import eftersom det är dålig praxis
from numpy import loadtxt, transpose, matmul, array, linspace
from numpy.linalg import inv as invert
import sys
import matplotlib.pyplot as plt

if len(sys.argv) != 3: #Ser till att rätt antal argument skickas in
    print("Error: Invalid format")
    print("Usage: python3 numpy_regression.py <filename> <degree>")
    sys.exit()

filename = sys.argv[1]
n = int(sys.argv[2])
M = loadtxt(f"{filename}")
XY = transpose(M)

X = XY[0]
Y= XY[1]

Xp  = array(powers(X,0,n)) #inte exakt som sagt i lab instruktionen, beror på att powers importeras
Yp  = array(powers(Y,1,1)) #då powers endast används 2 gånger är det inte värt att definiera en ny funktion för array(powers(...))
Xpt = Xp.transpose()

a = matmul(invert(matmul(Xpt,Xp)),matmul(Xpt,Yp))
a = a[:,0]
print(a)

def poly(a,x): #tar fram y(x) för alla x i x, med koefficienter a
    Y = []
    for j in x:
        c = 0
        for i in range(len(a)):
            c = c + (a[i]*(j**i)) #summerar alla a[i]*x^i
        Y.append(c)
    return Y
X2 = linspace(X[0],X[-1],100)
Y2 = poly(a,X2)
plt.plot(X,Y, "ro")
plt.plot(X2,Y2)
plt.show()