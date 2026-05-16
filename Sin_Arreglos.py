def es_palindromo_sin_arreglo(numero):
    # Los números negativos no son palíndromos (por el signo -)
    if numero < 0:
        return False
        
    numero_original = numero
    numero_invertido = 0
    
    while numero > 0:
        # 1. Extraer el último dígito
        digito = numero % 10
        # 2. Agregar el dígito al número invertido (recorriendo los anteriores a la izquierda)
        numero_invertido = (numero_invertido * 10) + digito
        # 3. Eliminar el último dígito del número original
        numero //= 10
        
    # Comparar el número invertido con el original
    return numero_original == numero_invertido

# Pruebas
print(es_palindromo_sin_arreglo(12321))  # True
print(es_palindromo_sin_arreglo(1234))   # False