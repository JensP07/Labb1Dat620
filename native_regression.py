from matrix import *
import sys
import matplotlib.pyplot as plt

if len(sys.argv) != 2: #Ser till att rätt antal argument skickas in
    print("Error: Invalid format")
    print("Usage: python3 native_regression.py <filename>")
    sys.exit()

filename = sys.argv[1]
M = loadtxt(f"{filename}")
if M == None: #ser till att load txt inte har returnerat None
    sys.exit()
XY = transpose(M)

X = XY[0]
Y= XY[1]

Xp  = powers(X,0,1)
Yp  = powers(Y,1,1)
Xpt = transpose(Xp)

[[b],[m]] = matmul(invert(matmul(Xpt,Xp)),matmul(Xpt,Yp))

Y2 = []
for i in X: #räknar ut y(x) för alla x i X
    Y2.append(i*m+b) 

plt.plot(X,Y, "ro")
plt.plot(X,Y2)
plt.show()
