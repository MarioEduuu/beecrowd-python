# //////////////////////// 1012

A,B,C = map(float, input().split())
area_triang = (A * C)/2
area_circ = (3.14159) * (C**2)
area_trap = ((A+B) * C)/2
area_quad = B**2
area_retang = A*B

print(f"TRIANGULO: {area_triang:.3f}")
print(f"CIRCULO: {area_circ:.3f}")
print(f"TRAPEZIO: {area_trap:.3f}")
print(f"QUADRADO: {area_quad:.3f}")
print(f"RETANGULO: {area_retang:.3f}")