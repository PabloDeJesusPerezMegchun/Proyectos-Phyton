import numpy as np
import matplotlib.pyplot as plt


bit_strings = ["0", "1", "10", "011", "11001", "101101"]
lengths = [len(s) for s in bit_strings]

plt.figure(figsize=(12, 8))

plt.subplot(3, 2, 1)
plt.bar(bit_strings, lengths, color='skyblue')
plt.title("(a) Longitud de cadena de bits")
plt.xlabel("Cadena de bits")
plt.ylabel("Número de bits")


pairs = [(1, 3), (2, 5), (3, 2), (4, 1), (5, 4)]
first_elements = [a for (a, b) in pairs]
labels = [f"({a},{b})" for (a,b) in pairs]

plt.subplot(3, 2, 2)
plt.bar(labels, first_elements, color='orange')
plt.title("(b) Primer elemento del par (a,b)")
plt.xlabel("Par (a,b)")
plt.ylabel("Primer elemento")


x = np.linspace(-5, 5, 400)
plt.subplot(3, 2, 3)
plt.plot(x, np.tanh(x))
plt.title("(c) f(x) = tanh(x)")
plt.grid(True)


plt.subplot(3, 2, 4)
plt.plot(x, 1 / (1 + np.exp(-x)))
plt.title("(d) f(x) = 1 / (1 + e^(-x))")
plt.grid(True)


x_e = np.linspace(-5, 5, 400)
x_e = x_e[x_e != 0]  
plt.subplot(3, 2, 5)
plt.plot(x_e, 1/x_e)
plt.title("(e) f(x) = 1/x")
plt.grid(True)


x_f = np.linspace(-5, 5, 400)
plt.subplot(3, 2, 6)
plt.plot(x_f, np.sqrt(x_f**2 + 1))
plt.title("(f) f(x) = sqrt(x^2 + 1)")
plt.grid(True)

plt.tight_layout()
plt.show()


