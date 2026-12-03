"""
ejecutar.py - Corre los dos módulos del proyecto con un solo comando.

    python ejecutar.py          # Caminata aleatoria + cadena de Markov
    python ejecutar.py rw       # solo Random_Walks
    python ejecutar.py mc       # solo Cadenas_Markov

Regenera las figuras y tablas en Random_Walks/results y Cadenas_Markov/results
(semilla fija 2026: siempre salen los mismos números).
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
MODULOS = {
    "rw": ("Caminata aleatoria", RAIZ / "Random_Walks" / "src" / "main.py"),
    "mc": ("Cadena de Markov", RAIZ / "Cadenas_Markov" / "src" / "main.py"),
}


def main() -> int:
    for paquete in ("numpy", "pandas", "matplotlib"):
        try:
            __import__(paquete)
        except ImportError:
            print(f"Falta {paquete}. Instala con:  {sys.executable} -m pip install -r requirements.txt")
            return 1
    eleccion = sys.argv[1:] or list(MODULOS)
    for clave in eleccion:
        if clave not in MODULOS:
            print(f"Opción desconocida: {clave}. Usa rw, mc o nada para correr ambos.")
            return 1
    for clave in eleccion:
        nombre, script = MODULOS[clave]
        print(f"\n=== {nombre} ===")
        codigo = subprocess.call([sys.executable, str(script)], cwd=str(RAIZ))
        if codigo != 0:
            return codigo
    print("\nListo. Figuras y tablas en results/ de cada módulo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
