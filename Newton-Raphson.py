import sympy as sp

def newton_raphson(expr_str, a, b, tol):
    # 1. Preparación simbólica
    x = sp.symbols('x')
    f_simbolica = sp.sympify(expr_str)
    df_simbolica = sp.diff(f_simbolica, x) # Derivada automática exacta
    
    # Convertimos a funciones numéricas rápidas
    f = sp.lambdify(x, f_simbolica, 'math')
    df = sp.lambdify(x, df_simbolica, 'math')

    # 2. Validación del intervalo (Teorema de Bolzano)
    if f(a) * f(b) >= 0:
        print("Aviso: No se garantiza una raiz en este intervalo (f(a) y f(b) tienen igual signo).")
    
    # 3. Punto inicial: Usamos el punto medio del intervalo dado
    xn = (a + b) / 2
    
    print(f"Buscando raiz en [{a}, {b}]")
    print(f"Derivada obtenida: f'(x) = {df_simbolica}")
    print(f"\n{'Iter':<6} {'x_n':<12} {'Error Relativo':<15}")
    print("-" * 45)

    error_rel = 1.0
    i = 1
    
    # 4. Bucle del método
    while error_rel > tol:
        fx = f(xn)
        dfx = df(xn)

        if dfx == 0:
            print("Error: Derivada nula. No se puede continuar.")
            break

        xn_nuevo = xn - fx / dfx
        
        # Calculamos error relativo
        error_rel = abs((xn_nuevo - xn) / xn_nuevo)
        
        print(f"{i:<6} {xn_nuevo:<12.6f} {error_rel:<15.6e}")

        # Actualizamos para la siguiente iteración
        xn = xn_nuevo
        i += 1
        
        if i > 50: # Seguridad para evitar bucles infinitos
            break

    # 5. Comprobación final
    print("-" * 45)
    print(f"Raiz hallada: {xn:.6f}")
    print(f"Comprobacion f(raiz) = {f(xn):.6e}")
    return xn

# --- Datos de entrada ---
funcion_texto = "x**2 - 2"
limite_a = 1
limite_b = 2
tolerancia = 0.04

newton_raphson(funcion_texto, limite_a, limite_b, tolerancia)