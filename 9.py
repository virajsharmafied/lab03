c = [36.5, 37.0, 39.2, 35.6, 38.7]
f = list(map(lambda x: x*1.8+32, c))
h = list(filter(lambda x: x>100, f))
print(h)
