import math
r = float(input())
a = float(input())
cord = {'r': r, 'a': a}

x = r * math.cos(a)
y = r * math.sin(a)
cord_cartesiano = {'x': x, 'y': y}
print(cord)
print(cord_cartesiano)