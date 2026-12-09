import argparse

from rag.config import cargar_config
from rag.embedder import Embedder
from rag.store import Indice
from rag.retriever import Retriever
from rag.generator import Generador


def mostrar_fuentes(resultados, completo):
    print("\nFuentes:")
    for r in resultados:
        print(f"  - {r['archivo']} | página {r['pagina']} | puntuación {r['puntuacion']}")
        if completo:
            print(r["texto"])
            print("-" * 60)


def responder(pregunta, retriever, generador, ver_trozos):
    trozos = retriever.recuperar(pregunta)
    if generador is not None:
        print("\nRespuesta:")
        print(generador.generar(pregunta, trozos))
    mostrar_fuentes(trozos, completo=ver_trozos or generador is None)


def main():
    parser = argparse.ArgumentParser(description="Hace preguntas sobre el documento indexado.")
    parser.add_argument("--pregunta", help="Una pregunta suelta. Si no, entra en modo conversación")
    parser.add_argument("--ver-trozos", action="store_true", help="Muestra el texto completo de los trozos")
    parser.add_argument("--sin-modelo", action="store_true", help="Solo busca trozos, sin generar respuesta")
    parser.add_argument("--config", default="config.yaml", help="Ruta del archivo de configuración")
    args = parser.parse_args()

    c = cargar_config(args.config)
    embedder = Embedder(
        c["embeddings"]["modelo"],
        c["embeddings"]["prefijo_pregunta"],
        c["embeddings"]["prefijo_trozo"],
    )
    indice = Indice(c["indice"]["ruta_bd"], c["indice"]["nombre_coleccion"])
    retriever = Retriever(embedder, indice, c["recuperacion"]["top_k"])

    generador = None
    if not args.sin_modelo:
        g = c["generacion"]
        generador = Generador(
            g["modelo"], g["url"], g["prompt"],
            g.get("temperatura", 0), g.get("max_tokens", 300),
        )

    if args.pregunta:
        responder(args.pregunta, retriever, generador, args.ver_trozos)
        return

    print("Escribe tu pregunta (o pulsa Enter sin escribir nada para salir).")
    while True:
        pregunta = input("\nPregunta: ").strip()
        if not pregunta:
            break
        responder(pregunta, retriever, generador, args.ver_trozos)


if __name__ == "__main__":
    main()