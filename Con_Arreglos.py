def es_palindromo_con_arreglo(numero):
    # Convertimos el número a string y luego a una lista (arreglo)
    digitos = list(str(numero))
    
    # Invertimos el arreglo
    digitos_invertidos = digitos[::-1] 
    
    # Si son iguales, es palíndromo
    return digitos == digitos_invertidos

# Pruebas
print(es_palindromo_con_arreglo(12321))  # True
print(es_palindromo_con_arreglo(1234))   # False