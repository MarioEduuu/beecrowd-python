# //////////////////////// 1012

a,b,c = map(float, input().split())
area_triang = (a * c)/2
area_circ = (3.14159) * (c**2)
area_trap = ((a+b) * c)/2
area_quad = b**2
area_retang = a*b

print(f"TRIANGULO: {area_triang:.3f}")
print(f"CIRCULO: {area_circ:.3f}")
print(f"TRAPEZIO: {area_trap:.3f}")
print(f"QUADRADO: {area_quad:.3f}")
print(f"RETANGULO: {area_retang:.3f}")