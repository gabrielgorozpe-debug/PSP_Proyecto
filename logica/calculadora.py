import math

class CalculadoraPSP:

    def regresion(self, x, y):
        n = len(x)
        x_avg = sum(x)/n
        y_avg = sum(y)/n

        num = sum((x[i]-x_avg)*(y[i]-y_avg) for i in range(n))
        den = sum((x[i]-x_avg)**2 for i in range(n))

        if den == 0:
            return None, None

        b1 = num/den
        b0 = y_avg - b1*x_avg
        return b0, b1


    def correlacion(self, x, y):
        n = len(x)
        x_avg = sum(x)/n
        y_avg = sum(y)/n

        num = sum((x[i]-x_avg)*(y[i]-y_avg) for i in range(n))
        den = math.sqrt(
            sum((x[i]-x_avg)**2 for i in range(n)) *
            sum((y[i]-y_avg)**2 for i in range(n))
        )

        if den == 0:
            return None, None

        r = num/den
        return r, r**2


    def prediccion(self, b0, b1, xk):
        return b0 + b1*xk


    def gamma(self, x):
        if x == 1:
            return 1
        if x == 0.5:
            return math.sqrt(math.pi)
        return (x-1)*self.gamma(x-1)


    def t_dist(self, x, dof):
        num = self.gamma((dof+1)/2)
        den = math.sqrt(dof*math.pi)*self.gamma(dof/2)
        return (num/den)*(1+(x**2)/dof)**(-(dof+1)/2)


    def simpson(self, x, dof):
        n = 10
        E = 0.00001

        def integral(n):
            W = x/n
            total = self.t_dist(0, dof) + self.t_dist(x, dof)

            for i in range(1, n):
                factor = 4 if i % 2 != 0 else 2
                total += factor * self.t_dist(i*W, dof)

            return (W/3)*total

        old = integral(n)

        while True:
            n *= 2
            new = integral(n)

            if abs(new - old) < E:
                return new

            old = new


    def inverse_t(self, p, dof):
        E = 0.00001
        x = 1.0
        delta = 0.5

        while True:
            integral = self.simpson(x, dof)
            value = 0.5 + integral

            diff = value - p

            if abs(diff) < E:
                return x

            if diff < 0:
                x += delta
            else:
                x -= delta
                delta /= 2


    def significancia(self, r, n):
        t = abs(r) * math.sqrt(n-2) / math.sqrt(1-r**2)
        dof = n-2

        p = self.simpson(t, dof)
        tail = 1 - (2*p)

        return t, tail


    def desviacion(self, x, y, b0, b1):
        n = len(x)
        sum_error = sum((y[i] - (b0 + b1*x[i]))**2 for i in range(n))
        return math.sqrt(sum_error/(n-2))


    def intervalo(self, x, y, b0, b1, xk):
        n = len(x)
        x_avg = sum(x)/n
        sum_x = sum((xi - x_avg)**2 for xi in x)

        sigma = self.desviacion(x, y, b0, b1)

        t_range = self.inverse_t(0.85, n-2)

        range_val = t_range * sigma * math.sqrt(
            1 + (1/n) + ((xk - x_avg)**2 / sum_x)
        )

        yk = self.prediccion(b0, b1, xk)

        return yk + range_val, yk - range_val