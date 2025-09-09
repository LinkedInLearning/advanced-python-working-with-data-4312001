# Demonstrate the usage of namdtuple objects

import collections
import matplotlib.pyplot as plt


# TODO: create a Point namedtuple
point = collections.namedtuple("Point", "x y") #Realmente estás creando una especie de clase --> Clase point

p1 = point(0, 0)
p2 = point(30, 40)

print(p1, p2)
print(p1.x, p1.y)

# TODO: use _replace to create a new instance
p2 = p1._replace(x = 25, y=100)
p3 = p2._replace(x = 50,y=200)
p4 = p3._replace(x=100, y=300)
p5 = p4._replace(x=200, y=400)

# Extraer coordenadas x e y
points = [p1, p2, p3, p4, p5]
x_values = [p.x for p in points]
y_values = [p.y for p in points]

# Graficar los puntos
plt.scatter(x_values, y_values)
plt.plot(x_values, y_values, color='orange', label='Línea que une los puntos')  # <--- Línea
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gráfico de puntos usando namedtuple')
plt.grid(True)
plt.savefig('grafico.png')