from decorators import logging_decorator

@logging_decorator
def calculate_sum(a, b):
 return a + b

result = calculate_sum(5, 7)
print("Результат:", result)