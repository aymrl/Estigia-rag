from rag.config import cargar_config
from rag.loader import cargar_documento
from rag.chunker import trocear
from rag.embedder import Embedder
from rag.store import Indice

c = cargar_config()
paginas = cargar_documento(c["documento"]["ruta"])
trozos = trocear(paginas, c["troceado"]["chunk_size"], c["troceado"]["chunk_overlap"])

e = Embedder(
    c["embeddings"]["modelo"],
    c["embeddings"]["prefijo_pregunta"],
    c["embeddings"]["prefijo_trozo"],
)
vectores = e.vectores_trozos([t["texto"] for t in trozos])

indice = Indice(c["indice"]["ruta_bd"], c["indice"]["nombre_coleccion"])
n = indice.reconstruir(trozos, vectores, e.nombre_modelo)
print(n, "trozos guardados")

pregunta = "How long can the satellite stay in orbit before re-entry?"
for r in indice.buscar(e.vector_pregunta(pregunta), c["recuperacion"]["top_k"]):
    print("-" * 60)
    print(r["archivo"], "| página", r["pagina"], "| puntuación", r["puntuacion"])
    print(r["texto"][:300])