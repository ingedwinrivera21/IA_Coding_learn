
import random

def tirar_dado():
    """Simula el lanzamiento de un dado de seis caras."""
    return random.randint(1, 6)

def crear_tablero(tamano=100):
    """Crea el tablero del juego con serpientes y escaleras."""
    serpientes_y_escaleras = {
        # Escaleras
        4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91,
        # Serpientes
        17: 7, 54: 34, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 79
    }
    return serpientes_y_escaleras, tamano

def jugar():
    """Función principal para iniciar el juego."""
    tablero, tamano_tablero = crear_tablero()
    posicion_jugador = 1

    print("¡Bienvenido a Serpientes y Escaleras!")

    while posicion_jugador < tamano_tablero:
        input("Presiona Enter para tirar el dado...")

        lanzamiento = tirar_dado()
        print(f"Has sacado un: {lanzamiento}")

        posicion_anterior = posicion_jugador
        posicion_jugador += lanzamiento

        if posicion_jugador > tamano_tablero:
            posicion_jugador = posicion_anterior  # El jugador no se mueve si el lanzamiento lo pasa del final
            print(f"¡Casi! Necesitas sacar exactamente {tamano_tablero - posicion_anterior} para ganar.")
            continue

        print(f"Mueves de la casilla {posicion_anterior} a la {posicion_jugador}")

        # Comprobar si hay una serpiente o escalera
        if posicion_jugador in tablero:
            posicion_final = tablero[posicion_jugador]
            if posicion_final > posicion_jugador:
                print(f"¡Subes por una escalera a la casilla {posicion_final}!")
            else:
                print(f"¡Bajas por una serpiente a la casilla {posicion_final}!")
            posicion_jugador = posicion_final

        if posicion_jugador == tamano_tablero:
            print("¡Felicidades! ¡Has ganado el juego!")
            break

if __name__ == "__main__":
    jugar()
