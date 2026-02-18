numbers = [12, 15, 18, 20, 24, 30]
result = map(lambda x: x+3, filter(lambda x: x%5==0, numbers))
print(list(result))