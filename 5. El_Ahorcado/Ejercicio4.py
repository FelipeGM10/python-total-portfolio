def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def contar_primos(hasta):
    cantidad_primos = 0
    primos = []
    for num in range(2, hasta):
        if es_primo(num):
            primos.append(num)
            cantidad_primos += 1
    print(primos)
    return cantidad_primos

# Ejemplo de uso:
numero = 14  # Cambia este valor por el número hasta el cual quieres contar los primos
print(f"La cantidad de números primos entre 0 y {numero} es: {contar_primos(numero)}")
