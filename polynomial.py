class Polynomial:
    """Polinomio de una variable. El índice de cada coeficiente es su potencia."""

    def __init__(self, coefficients=None, size=None):
        if coefficients is None:                      
            self._coef = [0.0]
        elif isinstance(coefficients, Polynomial):  
            self._coef = coefficients._coef.copy()
        else:                                      
            if size is None:
                size = len(coefficients)
            if size < 0 or size > len(coefficients):
                raise ValueError("Tamaño inválido")
            self._coef = [float(coefficients[i]) for i in range(size)]
            self._trim()

    def __del__(self):
        self._coef = None


    def _trim(self):
        while len(self._coef) > 1 and self._coef[-1] == 0:
            self._coef.pop()
        if not self._coef:
            self._coef = [0.0]

    def assign(self, other):
        if self is not other:
            self._coef = other._coef.copy()
        return self

    def _get(self, power):
        return self._coef[power] if power < len(self._coef) else 0.0


    def __add__(self, other):
        n = max(self.size(), other.size())
        return Polynomial([self._get(i) + other._get(i) for i in range(n)])


    def __sub__(self, other):
        n = max(self.size(), other.size())
        return Polynomial([self._get(i) - other._get(i) for i in range(n)])


    def __mul__(self, other):
        result = [0.0] * (self.size() + other.size() - 1)
        for i, a in enumerate(self._coef):
            for j, b in enumerate(other._coef):
                result[i + j] += a * b
        return Polynomial(result)


    def __eq__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented
        n = max(self.size(), other.size())
        return all(self._get(i) == other._get(i) for i in range(n))


    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result


    def __call__(self, x):
        result = 0.0
        for c in reversed(self._coef):
            result = result * x + c
        return result

    def __getitem__(self, power):
        if power < 0:
            raise IndexError("La potencia no puede ser negativa")
        return self._get(power)


    def __setitem__(self, power, value):
        if power < 0:
            raise IndexError("La potencia no puede ser negativa")
        if power >= self.size():
            self.resize(power + 1)
        self._coef[power] = float(value)
        self._trim()

    def degree(self):
        for i in range(self.size() - 1, 0, -1):
            if self._coef[i] != 0:
                return i
        return 0

    def size(self):
        return len(self._coef)

    def derivative(self):
        return Polynomial([i * self._coef[i] for i in range(1, self.size())])

    def integral(self):
        return Polynomial([0.0] + [c / (i + 1) for i, c in enumerate(self._coef)])

    def resize(self, n):
        if n < 1:
            raise ValueError("El tamaño debe ser al menos 1")
        if n < self.size():
            del self._coef[n:]
            self._trim()
        else:
            self._coef.extend([0.0] * (n - self.size()))

    def __str__(self):
        terms = []
        for i in range(self.degree(), -1, -1):
            c = self._coef[i]
            if c == 0:
                continue
            var = "" if i == 0 else "x" if i == 1 else f"x^{i}"
            sign = "-" if c < 0 else "+"
            terms.append(f"{sign} {abs(c):g}{var}")
        if not terms:
            return "0"
        text = " ".join(terms)
        return text[2:] if text.startswith("+") else "-" + text[2:]


if __name__ == "__main__":
    p = Polynomial([5, 2, 3], 3)   # 3x^2 + 2x + 5
    q = Polynomial([1, 1], 2)      # x + 1

    print("P(x) =", p)
    print("Q(x) =", q)
    print("P + Q =", p + q)
    print("P - Q =", p - q)
    print("P * Q =", p * q)
    print("P == Q:", p == q)
    print("P != Q:", p != q)
    print("P(2) =", p(2))
    print("P[1] =", p[1])
    print("Grado:", p.degree())
    print("Tamaño:", p.size())
    print("Derivada:", p.derivative())
    print("Integral:", p.integral())

    r = Polynomial(p)              
    r[2] = 0
    print("Copia modificada:", r, "| Original:", p)
