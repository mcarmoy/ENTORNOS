# 1. Hola, variable
# Objetivo: declarar variables y print.
print("--- 1. Hola, variable ---")
persona = "Pepe"
print("Hola,", persona)

# Comentario sobre el cambio de valor:
# Si cambias el valor de 'persona' (ej: persona = "Ana"),
# la variable almacenará "Ana" en lugar de "Pepe", y la siguiente
# vez que se imprima 'persona' se mostrará el nuevo valor.
persona = "Ana"
print("Hola, con nuevo valor:", persona)
print("-" * 25)

# 2. Tu primer input
# Objetivo: leer texto del usuario.
print("--- 2. Tu primer input ---")
# La función input() pausa el programa y espera que el usuario escriba algo y presione Enter.
nombre = input("Por favor, introduce tu nombre: ")
print("Hola", nombre)
print("-" * 25)

# 3. Edad correcta
# Objetivo: convertir tipos.
print("--- 3. Edad correcta ---")
from datetime import date
try:
    # input() devuelve una cadena (string), incluso si se escribe un número.
    # int() se usa para convertir esa cadena a un número entero.
    # Si la cadena no es un número válido, int() lanzará un ValueError.
    nacimiento_str = input("Introduce tu año de nacimiento (ej: 2000): ")
    nacimiento_int = int(nacimiento_str)

    # Calculamos la edad.
    # date.today().year obtiene el año actual.
    edad = date.today().year - nacimiento_int
    print(f"Tienes aproximadamente {edad} años.")
except ValueError:
    print("Error: El año de nacimiento introducido no es un número válido.")
print("-" * 25)

# 4. Captura el error
# Objetivo: try/except básicos.
print("--- 4. Captura el error ---")
try:
    # Se repite la lógica del ejercicio 3 dentro de un bloque try.
    año_nacimiento_str = input("Introduce tu año de nacimiento para el ejercicio 4: ")
    año_nacimiento_int = int(año_nacimiento_str)

    edad_calc = date.today().year - año_nacimiento_int
    print(f"Tu edad calculada es: {edad_calc} años.")

except ValueError:
    # Si int(año_nacimiento_str) falla porque el usuario no escribió un número,
    # se ejecuta el bloque except.
    print("Introduce un año válido.")
print("-" * 25)

# 5. Sumadora mínima
# Objetivo: operar con números vs cadenas.
print("--- 5. Sumadora mínima ---")
num1_str = input("Introduce el primer número: ")
num2_str = input("Introduce el segundo número: ")

# Demostración de suma de cadenas (concatenación)
suma_cadenas = num1_str + num2_str
print(f"Suma como cadenas (concatenación): {num1_str} + {num2_str} = {suma_cadenas}")
print("El resultado es la unión de los textos, no la suma matemática.")

# Corrección con int()
try:
    num1_int = int(num1_str)
    num2_int = int(num2_str)
    suma_int = num1_int + num2_int
    print(f"Suma como números (matemática): {num1_int} + {num2_int} = {suma_int}")
except ValueError:
    print("No se pueden convertir los inputs a números enteros para la suma.")
print("-" * 25)


# 6. Operadores en acción
# Objetivo: practicar + - * / // % ** y +=.
print("--- 6. Operadores en acción ---")
a = 15
b = 4
print(f"Con a = {a} y b = {b}:")

print(f"Suma (a + b): {a + b}")         # Suma
print(f"Resta (a - b): {a - b}")       # Resta
print(f"Multiplicación (a * b): {a * b}") # Multiplicación
print(f"División (a / b): {a / b}")     # División de punto flotante
print(f"División entera (a // b): {a // b}") # División que descarta el decimal
print(f"Módulo (a % b): {a % b}")       # Resto de la división
print(f"Exponenciación (a ** b): {a ** b}") # Potencia

# Operador de asignación con suma
a += 5 # Es equivalente a a = a + 5
print(f"Después de a += 5, a es: {a}")
a = 15 # Restablecemos 'a'
print("-" * 25)

# 7. Longitud de una palabra
# Objetivo: len() y print.
print("--- 7. Longitud de una palabra ---")
palabra = input("Introduce una palabra: ")
longitud = len(palabra)
print(f"La palabra '{palabra}' tiene {longitud} caracteres.")
print("-" * 25)

# 8. Limpia y formatea
# Objetivo: strip, lower, upper.
print("--- 8. Limpia y formatea ---")
frase_original = input("Escribe una frase (puedes poner espacios al inicio y final): ")
# Ejemplo: "  Esto es una prueba  "

print(f"Original: '{frase_original}'")
print(f"Con strip() (quita espacios de inicio/fin): '{frase_original.strip()}'")
print(f"En minúsculas (lower()): '{frase_original.lower()}'")
print(f"En mayúsculas (upper()): '{frase_original.upper()}'")
print("-" * 25)

# 9. Mi primera f-string
# Objetivo: f-strings.
print("--- 9. Mi primera f-string ---")
nombre_f = "Pepe"
edad_f = 20
# Uso básico de f-string para insertar variables en texto
print(f"{nombre_f} tiene {edad_f} años.")

# Extensión: alineación de decimales :6.3f
pi = 3.14159265
# :6.3f significa: 6 caracteres de ancho total (incluyendo el punto decimal),
# y 3 dígitos después del punto decimal (flotante 'f').
print(f"Número Pi formateado con :6.3f: |{pi:6.3f}|")
# Nota: La alineación por defecto es a la derecha, de ahí los espacios antes del 3.
print("-" * 25)

# 10. Caracteres Unicode
# Objetivo: chr() y curiosidad por Unicode.
print("--- 10. Caracteres Unicode ---")
# La función chr() toma un código entero (decimal o hexadecimal)
# y devuelve el carácter Unicode correspondiente.

# Códigos comunes de emojis (en hexadecimal para este ejemplo):
# 0x1F600 es CARA SONRIENTE
# 0x1F4BB es ORDENADOR PORTÁTIL
# 0x1F914 es CARA PENSATIVA
emoji1 = chr(0x1F600)
emoji2 = chr(0x1F4BB)
emoji3 = chr(0x1F914)

print("Algunos emojis de ejemplo:")
print(f"Sonrisa: {emoji1}")
print(f"Portátil: {emoji2}")
print(f"Pensativo: {emoji3}")
print("-" * 25)