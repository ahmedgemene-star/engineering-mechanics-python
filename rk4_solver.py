def rk4(f, x0, y0, h, steps):
    x, y = x0, y0
    results = [(x, y)]
    for _ in range(steps):
        k1 = h * f(x, y)
        k2 = h * f(x + h / 2, y + k1 / 2)
        k3 = h * f(x + h / 2, y + k2 / 2)
        k4 = h * f(x + h, y + k3)
        y += (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x += h
        results.append((round(x, 4), round(y, 6)))
    return results

if __name__ == "__main__":
    # Example: dy/dx = x + y, y(0) = 1
    sol = rk4(lambda x, y: x + y, 0, 1, 0.1, 10)
    for point in sol:
        print(point)
