class NavegadorWeb:
    """Gestiona la navegación web utilizando dos pilas (LIFO) con capacidad limitada."""

    def __init__(self, limite_historial: int = 5):
        self.pila_atras: list[str] = []
        self.pila_adelante: list[str] = []
        self.pagina_actual: str | None = None
        self.limite_historial: int = limite_historial

    def visitar(self, url: str) -> None:
        """Visita una URL. Si la pila 'atrás' excede el límite, elimina el elemento más antiguo."""
        if self.pagina_actual is not None:
            self.pila_atras.append(self.pagina_actual)

            # Control de tamaño máximo: elimina el elemento en el fondo (índice 0)
            if len(self.pila_atras) > self.limite_historial:
                removido = self.pila_atras.pop(0)
                print(
                    f"\n[i] Límite de historial alcanzado ({self.limite_historial}). Se eliminó: {removido}"
                )

        self.pagina_actual = url
        self.pila_adelante.clear()
        print(f"\n[✓] Visitando: {self.pagina_actual}")

    def atras(self) -> None:
        """Regresa a la página anterior en el historial."""
        if not self.pila_atras:
            print("\n[!] No hay páginas anteriores a las cuales regresar.")
            return

        if self.pagina_actual is not None:
            self.pila_adelante.append(self.pagina_actual)

        self.pagina_actual = self.pila_atras.pop()
        print(f"\n[←] Retrocedido a: {self.pagina_actual}")

    def adelante(self) -> None:
        """Avanza a la página siguiente si se había retrocedido."""
        if not self.pila_adelante:
            print("\n[!] No hay páginas hacia adelante para avanzar.")
            return

        if self.pagina_actual is not None:
            self.pila_atras.append(self.pagina_actual)

        self.pagina_actual = self.pila_adelante.pop()
        print(f"\n[→] Avanzado a: {self.pagina_actual}")

    def limpiar_historial(self) -> None:
        """Vacía completamente ambas pilas de historial y restablece la página actual."""
        self.pila_atras.clear()
        self.pila_adelante.clear()
        self.pagina_actual = None
        print("\n[✓] Se ha limpiado todo el historial de navegación.")

    def mostrar_estado(self) -> None:
        """Imprime la página activa, el límite y la estructura interna de ambas pilas."""
        print("\n" + "=" * 55)
        print(
            f"   ESTADO DEL NAVEGADOR (Límite historial: {self.limite_historial})"
        )
        print("=" * 55)
        print(f" PÁGINA ACTUAL : {self.pagina_actual or '[Ninguna]'}")
        print("-" * 55)

        print(
            f" PILA ATRÁS ({len(self.pila_atras)}/{self.limite_historial}):"
        )
        if self.pila_atras:
            for i, url in enumerate(self.pila_atras):
                marca = " (Cima/Top)" if i == len(self.pila_atras) - 1 else ""
                print(f"   [{i + 1}] {url}{marca}")
        else:
            print("   [ Vacía ]")

        print("-" * 55)

        print(f" PILA ADELANTE ({len(self.pila_adelante)}):")
        if self.pila_adelante:
            for i, url in enumerate(self.pila_adelante):
                marca = " (Cima/Top)" if i == len(self.pila_adelante) - 1 else ""
                print(f"   [{i + 1}] {url}{marca}")
        else:
            print("   [ Vacía ]")
        print("=" * 55)


def main():
    navegador = NavegadorWeb(limite_historial=3)
    navegador.visitar("inicio.com")

    while True:
        print("\n--- MENÚ NAVEGADOR WEB ---")
        print("1. Visitar nueva página")
        print("2. Ir Atrás (←)")
        print("3. Ir Adelante (→)")
        print("4. Ver estado de las pilas")
        print("5. Limpiar todo el historial")
        print("6. Salir")

        opcion = input("Selecciona una opción (1-6): ").strip()

        if opcion == "1":
            nueva_url = input("Ingresa la dirección URL: ").strip()
            if nueva_url:
                navegador.visitar(nueva_url)
            else:
                print("\n[!] La URL no puede estar vacía.")
        elif opcion == "2":
            navegador.atras()
        elif opcion == "3":
            navegador.adelante()
        elif opcion == "4":
            navegador.mostrar_estado()
        elif opcion == "5":
            navegador.limpiar_historial()
        elif opcion == "6":
            print("\nCerrando el navegador...")
            break
        else:
            print(
                "\n[!] Opción no válida. Ingresa un número entre 1 y 6."
            )


if __name__ == "__main__":
    main()