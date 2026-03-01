def main():
    
    matriz = [[0] * 5 for _ in range(5)]

    print("═" * 50)
    print("       INGRESO DE MATRIZ 5 × 5")
    print("═" * 50)
    print("Ingrese 25 números enteros:\n")

    for i in range(5):
        for j in range(5):
            while True:
                try:
                    valor = int(input(f"  Posición [{i}][{j}]: "))
                    matriz[i][j] = valor
                    break
                except ValueError:
                    print("   → Error: ingrese solo números enteros")

    print("\n" + "═" * 50)
    print("         MATRIZ INGRESADA")
    print("═" * 50)

    for fila in matriz:
        for num in fila:
            print(f"{num:6d}", end="")   
        print()                           

    print("═" * 50)
    print("¡Listo! Puedes copiar la matriz si lo necesitas.")


if __name__ == "__main__":
    main()