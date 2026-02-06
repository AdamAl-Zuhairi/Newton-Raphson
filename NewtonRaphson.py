import sympy
from sympy import lambdify

def main():
    x = sympy.symbols('x')
    inputSteps = int(input("Enter number of steps: "))
    inputX0 = float(input("Enter the initial value: "))
    inputEq = input("Enter the function (must be valid python math, must use variable x, ** is to the power of, exp for e^): ")
    prev = inputX0
    curr = 0
    expr = sympy.sympify(inputEq)
    f = lambdify(x, expr, "math")
    exprDiff = sympy.diff(expr, x)
    g = lambdify(x, exprDiff, "math")
    p1 = sympy.plot(expr,(x,-2,2), show=False)
    for i in range(inputSteps):
        curr = prev - (f(prev)/g(prev))
        prev = curr
    print(curr)
    p1.show()
main()