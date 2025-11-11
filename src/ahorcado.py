"""
Juego del Ahorcado
==================

Práctica de programación que evalúa:
- Variables y tipos de datos primitivos
- Sentencias condicionales
- Sentencias iterativas
- Manipulación de strings

Autor
-----
Antonio Manuel Perez Gomez

Fecha
-----
2025-11-07
"""
def limpiar_pantalla():
    """
    Imprime varias líneas en blanco para "limpiar" la consola.

    Esta función ayuda a que el jugador 2 no vea la palabra introducida
    por el jugador 1 al ocultarla en la consola.
    """
    print("\n" * 50)


def solicitar_palabra():
    """
    Solicita una palabra al jugador 1.

    La palabra debe tener mínimo 5 caracteres y solo contener letras.

    Returns
    -------
    str
        La palabra a adivinar en mayúsculas.
    """
    palabra = input("Inserte una palabra de minimo 5 caracteres: ")
    while not palabra.isalpha() or len(palabra) < 5:
        palabra = input("Inserte una palabra de minimo 5 caracteres: ")
    palabra = palabra.upper()
    return palabra


def solicitar_letra(letras_usadas):
    """
    Solicita una letra al jugador 2.

    La letra debe ser válida (solo una letra) y no estar ya usada.

    Parameters
    ----------
    letras_usadas : list of str
        Lista de letras ya introducidas.

    Returns
    -------
    str
        La letra introducida en mayúsculas.
    """
    letra = input("Inserte una letra: ")
    while not letra.isalpha() or len(letra) != 1 or letra.upper() in letras_usadas:
        letra = input("Inserte UNA letra: ")
    letra = letra.upper()
    letras_usadas.append(letra)
    return letra


def mostrar_estado(palabra_oculta, intentos, letras_usadas):
    """
    Muestra el estado actual del juego.

    Parameters
    ----------
    palabra_oculta : str
        La palabra con '_' por letras no adivinadas y letras reveladas.
    intentos : int
        Número de intentos restantes.
    letras_usadas : list of str
        Lista de letras ya usadas.
    """
    print(f"Intentos restantes: {intentos}")
    print("Palabra: ", " ".join(palabra_oculta))
    print(f"Letras usadas: {', '.join(letras_usadas)}")


def actualizar_palabra_oculta(palabra, palabra_oculta, letras_usadas):
    """
    Actualiza la palabra oculta revelando las apariciones de las letras adivinadas.

    Revisa cada carácter de la palabra original y, si la letra aparece en
    `letras_usadas`, la coloca en la posición correspondiente de
    `palabra_oculta`.

    Parameters
    ----------
    palabra : str
        La palabra completa a adivinar.
    palabra_oculta : str
        La palabra actual con '_' y letras adivinadas.
    letras_usadas : list of str
        Lista de letras que se han intentado hasta ahora.

    Returns
    -------
    str
        La palabra oculta actualizada con las letras reveladas.
    """
    lista_oculta = list(palabra_oculta)

    for indice, caracter in enumerate(palabra):
        if caracter in letras_usadas:
            lista_oculta[indice] = caracter

    return "".join(lista_oculta)


def jugar():
    """
    Función principal que ejecuta el juego del ahorcado.
    """
    print("=== JUEGO DEL AHORCADO ===\n")

    INTENTOS_MAXIMOS = 5

    palabra = solicitar_palabra()

    limpiar_pantalla()

    intentos = INTENTOS_MAXIMOS
    palabra_oculta = "_" * len(palabra)

    letras_usadas = []
    juego_terminado = False

    print("Jugador 2: ¡Adivina la palabra!\n")

    while intentos > 0 and not juego_terminado:
        mostrar_estado(palabra_oculta, intentos, letras_usadas)
        letra = solicitar_letra(letras_usadas)

        if letra in palabra:
            palabra_oculta = actualizar_palabra_oculta(palabra, palabra_oculta, letras_usadas)
            print("Acierto, la letra se encuentra dentro de la palabra.")
            if "_" not in palabra_oculta:
                juego_terminado = True
        else:
            intentos -= 1
            print("Fallo, -1 vida.")

    if juego_terminado:
        print(f"Enhorabuena! Usted acertó la palabra: {palabra}")
    else:
        print(f"Has perdido. La palabra correcta era {palabra}")


def main():
    """
    Punto de entrada del programa.
    """
    jugar()

    jugar_otra_vez = input("\n¿Quieres jugar otra vez? (s/n): ")
    if jugar_otra_vez.lower() == 's':
        main()


if __name__ == "__main__":
    main()