import sympy as sp

# ==========================================================
# CONFIGURACIÓN DE LA FUNCIÓN Y LÍMITES
# ========================== ================================
def f_analitica(x, is_sym=False):
    """
    is_sym: booleano para decidir si usamos funciones de sympy o math
    """
    if is_sym:
        return 3 * x * sp.sqrt(x**2 + 1)
    else:
        # Usamos exponente 0.5 para la raíz cuadrada en cálculo numérico
        return 3 * x * (x**2 + 1)**0.5

limite_a = 0
limite_b = 1
n_particiones = 4  # Puedes variar este número para ver cómo cambia el error
# ==========================================================

def ejecutar_calculo():
    x_sym = sp.Symbol('x')
    
    # 1. CÁLCULO DEL VALOR REAL (Exacto)
    expresion = f_analitica(x_sym, is_sym=True)
    valor_real_simbolico = sp.integrate(expresion, (x_sym, limite_a, limite_b))
    valor_real = float(valor_real_simbolico)
    
    # 2. CÁLCULO DE SUMA DE RIEMANN (Izquierda)
    delta_x = (limite_b - limite_a) / n_particiones
    suma_aprox = 0
    
    for i in range(n_particiones):
        punto_x = limite_a + i * delta_x
        suma_aprox += f_analitica(punto_x) * delta_x
    
    # 3. CÁLCULO DEL ERROR RELATIVO
    error_relativo = abs((valor_real - suma_aprox) / valor_real) * 100

    # 4. MOSTRAR RESULTADOS
    print(f"Función: f(x) = 3x * sqrt(x^2 + 1)")
    print(f"Límites: [{limite_a}, {limite_b}] | Particiones: {n_particiones}")
    print("-" * 50)
    print(f"Valor Real (SymPy):      {valor_real:.10f}  ({valor_real_simbolico})")
    print(f"Valor Riemann (Aprox):   {suma_aprox:.10f}")
    print(f"Error Relativo:          {error_relativo:.6f}%")
    print("-" * 50)

if __name__ == "__main__":
    ejecutar_calculo()