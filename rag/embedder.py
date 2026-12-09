from sentence_transformers import SentenceTransformer


class Embedder:
    def __init__(self, nombre_modelo, prefijo_pregunta="", prefijo_trozo=""):
        self.nombre_modelo = nombre_modelo
        self.prefijo_pregunta = prefijo_pregunta
        self.prefijo_trozo = prefijo_trozo
        self.modelo = SentenceTransformer(nombre_modelo)

    def vectores_trozos(self, textos):
        textos = [self.prefijo_trozo + t for t in textos]
        vectores = self.modelo.encode(
            textos, normalize_embeddings=True, show_progress_bar=True
        )
        return vectores.tolist()

    def vector_pregunta(self, pregunta):
        vector = self.modelo.encode(
            self.prefijo_pregunta + pregunta, normalize_embeddings=True
        )
        return vector.tolist()