def multiply(num1, num2):
    result = num1 * num2
    return result

x = multiply(5, 10)
print(x)  # Output: 50

multiply_lambda = lambda num1, num2: num1 * num2
y = multiply_lambda(5, 10)
print(y)  # Output: 50 ->