import argparse
import time

from rag.config import cargar_config
from rag.loader import cargar_documento
from rag.chunker import trocear
from rag.embedder import Embedder
from rag.store import Indice


def main():
    parser = argparse.ArgumentParser(
        description="Reconstruye el índice desde cero con un documento."
    )
    parser.add_argument("--doc", help="Ruta del documento. Si no se indica, usa la del config.yaml")
    parser.add_argument("--config", default="config.yaml", help="Ruta del archivo de configuración")
    args = parser.parse_args()

    c = cargar_config(args.config)
    ruta = args.doc or c["documento"]["ruta"]

    inicio = time.time()
    print(f"Leyendo: {ruta}")
    paginas = cargar_documento(ruta)
    trozos = trocear(paginas, c["troceado"]["chunk_size"], c["troceado"]["chunk_overlap"])
    print(f"{len(paginas)} páginas, {len(trozos)} trozos")

    embedder = Embedder(
        c["embeddings"]["modelo"],
        c["embeddings"]["prefijo_pregunta"],
        c["embeddings"]["prefijo_trozo"],
    )
    vectores = embedder.vectores_trozos([t["texto"] for t in trozos])

    indice = Indice(c["indice"]["ruta_bd"], c["indice"]["nombre_coleccion"])
    n = indice.reconstruir(trozos, vectores, embedder.nombre_modelo)

    print(f"Índice reconstruido con {n} trozos en {time.time() - inicio:.0f} s")


if __name__ == "__main__":
    main()