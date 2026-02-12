import math

def biseccion(f, a, b, tol):
    if f(a) * f(b) >= 0:
        return "No hay cambio de signo en el intervalo."

    print(f"{'Iter':<6} {'m (Raiz)':<12} {'Error Relativo':<15}")
    print("-" * 40)

    m_anterior = 0 
    error_rel = 1.0 
    i = 1

    while error_rel > tol:
        m = (a + b) / 2
        fm = f(m)
        
        if i > 1:
            error_rel = abs((m - m_anterior) / m)
            print(f"{i:<6} {m:<12.6f} {error_rel:<15.6e}")
        else:
            print(f"{i:<6} {m:<12.6f} {'--------':<15}")

        if i > 1 and error_rel <= tol:
            break

        if f(a) * fm < 0:
            b = m
        else:
            a = m
        
        m_anterior = m 
        i += 1

    return m

# --- Ejemplo de uso y Comprobación ---

# Definimos la función
func = lambda x: (x-2)**2 - math.log(x)

# Ejecutamos el método
raiz = biseccion(func, 1, 2, 0.04)

if isinstance(raiz, float):
    print("-" * 40)
    print(f"Raiz hallada: {raiz:.6f}")
    
    # SECCIÓN DE COMPROBACIÓN
    # Evaluamos la raíz en la función original
    comprobacion = func(raiz)
    print(f"Comprobacion f(raiz) = {comprobacion:.6e}")
    
    if abs(comprobacion) < 0.1: # Un margen de tolerancia visual
        print("Resultado: La comprobacion es exitosa.")