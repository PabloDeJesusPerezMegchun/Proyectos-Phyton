import numpy as np
import matplotlib.pyplot as plt


x1 = np.linspace(-5, 5, 400)
f_a = -3*x1 + 4


x2 = np.linspace(-4, 4, 400)
f_b = -3*x2**2 + 7

x3_left = np.linspace(-10, -2.2, 300)
x3_right = np.linspace(-1.8, 10, 300)
f_c_left = (x3_left + 1) / (x3_left + 2)
f_c_right = (x3_right + 1) / (x3_right + 2)


x4 = np.linspace(-2, 2, 400)
f_d = x4**5 + 1

plt.figure(figsize=(12, 10))


plt.subplot(2, 2, 1)
plt.plot(x1, f_a, label='f(x) = -3x + 4')
plt.title('(a) f(x) = -3x + 4 (lineal, biyectiva)')
plt.axhline(0, color='k', linewidth=0.6)
plt.axvline(0, color='k', linewidth=0.6)
plt.legend()
plt.grid(True)


plt.subplot(2, 2, 2)
plt.plot(x2, f_b, label='f(x) = -3x^2 + 7')
plt.title('(b) f(x) = -3x^2 + 7 (parábola, no inyectiva)')
plt.axhline(7, color='gray', linestyle='--', linewidth=0.8, label='y=7 (máx)')
plt.legend()
plt.grid(True)


plt.subplot(2, 2, 3)
plt.plot(x3_left, f_c_left, label='(x+1)/(x+2) (x<-2)')
plt.plot(x3_right, f_c_right, label='(x+1)/(x+2) (x>-2)')
plt.axvline(-2, color='red', linestyle='--', linewidth=1, label='x=-2 (asint. vertical)')
plt.axhline(1, color='purple', linestyle='--', linewidth=1, label='y=1 (asint. horizontal)')
plt.title('(c) f(x) = (x+1)/(x+2)  Domain: R \\ {-2}')
plt.ylim(-10, 10)
plt.xlim(-10, 10)
plt.legend()
plt.grid(True)


plt.subplot(2, 2, 4)
plt.plot(x4, f_d, label='f(x) = x^5 + 1')
plt.title('(d) f(x) = x^5 + 1 (estrictamente creciente, biyectiva)')
plt.axhline(0, color='k', linewidth=0.6)
plt.axvline(0, color='k', linewidth=0.6)
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
