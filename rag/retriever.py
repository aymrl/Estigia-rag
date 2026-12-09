class Retriever:
    def __init__(self, embedder, indice, top_k):
        try:
            guardado = indice.modelo_guardado()
        except Exception:
            raise RuntimeError("No hay índice todavía. Ejecuta primero: python ingest.py")

        if guardado != embedder.nombre_modelo:
            raise RuntimeError(
                f"El índice se creó con '{guardado}' pero el config usa "
                f"'{embedder.nombre_modelo}'. Ejecuta de nuevo: python ingest.py"
            )

        self.embedder = embedder
        self.indice = indice
        self.top_k = top_k

    def recuperar(self, pregunta):
        vector = self.embedder.vector_pregunta(pregunta)
        return self.indice.buscar(vector, self.top_k)