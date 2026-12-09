import requests


class Generador:
    def __init__(self, modelo, url, plantilla, temperatura=0, max_tokens=300):
        self.modelo = modelo
        self.url = url.rstrip("/")
        self.plantilla = plantilla
        self.temperatura = temperatura
        self.max_tokens = max_tokens

    def construir_prompt(self, pregunta, trozos):
        contexto = "\n\n".join(
            f"[{t['archivo']}, página {t['pagina']}]\n{t['texto']}" for t in trozos
        )
        return self.plantilla.format(contexto=contexto, pregunta=pregunta)

    def generar(self, pregunta, trozos):
        prompt = self.construir_prompt(pregunta, trozos)
        try:
            r = requests.post(
                f"{self.url}/api/generate",
                json={
                    "model": self.modelo,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": self.temperatura,
                        "num_predict": self.max_tokens,
                    },
                },
                timeout=300,
            )
        except requests.exceptions.ConnectionError:
            raise RuntimeError(
                f"No consigo conectar con Ollama en {self.url}. "
                "¿Está abierto? Prueba a abrirlo desde el menú de Windows."
            )

        if r.status_code == 404:
            raise RuntimeError(
                f"Ollama no tiene el modelo '{self.modelo}'. "
                f"Descárgalo con: ollama pull {self.modelo}"
            )
        r.raise_for_status()
        return r.json()["response"].strip()