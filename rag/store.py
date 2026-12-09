import chromadb


class Indice:
    def __init__(self, ruta_bd, nombre_coleccion):
        self.cliente = chromadb.PersistentClient(path=ruta_bd)
        self.nombre = nombre_coleccion

    def reconstruir(self, trozos, vectores, nombre_modelo):
        # Borra el índice anterior si existe
        try:
            self.cliente.delete_collection(self.nombre)
        except Exception:
            pass

        coleccion = self.cliente.create_collection(
            name=self.nombre,
            metadata={"hnsw:space": "cosine", "modelo_embeddings": nombre_modelo},
        )

        for i in range(0, len(trozos), 100):
            lote = trozos[i:i + 100]
            coleccion.add(
                ids=[f"t{t['trozo']}" for t in lote],
                documents=[t["texto"] for t in lote],
                embeddings=vectores[i:i + 100],
                metadatas=[
                    {"archivo": t["archivo"], "pagina": t["pagina"], "trozo": t["trozo"]}
                    for t in lote
                ],
            )
        return coleccion.count()

    def modelo_guardado(self):
        coleccion = self.cliente.get_collection(self.nombre)
        return (coleccion.metadata or {}).get("modelo_embeddings")

    def buscar(self, vector_pregunta, top_k):
        coleccion = self.cliente.get_collection(self.nombre)
        r = coleccion.query(query_embeddings=[vector_pregunta], n_results=top_k)
        resultados = []
        for texto, meta, dist in zip(
            r["documents"][0], r["metadatas"][0], r["distances"][0]
        ):
            resultados.append({
                "texto": texto,
                "archivo": meta["archivo"],
                "pagina": meta["pagina"],
                "trozo": meta["trozo"],
                "puntuacion": round(1 - dist, 3),
            })
        return resultados