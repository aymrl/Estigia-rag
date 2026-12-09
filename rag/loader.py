import re
from pathlib import Path
from pypdf import PdfReader


def limpiar_texto(texto):
    # Quita las líneas de puntos de los índices (". . . . ." o ".....")
    texto = re.sub(r"(?:\s?\.){4,}", " ", texto)
    # Reduce espacios repetidos a uno solo
    texto = re.sub(r"[ \t]{2,}", " ", texto)
    return texto.strip()


def cargar_documento(ruta):
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"No encuentro el archivo: {ruta}")

    extension = ruta.suffix.lower()
    paginas = []

    if extension == ".pdf":
        lector = PdfReader(str(ruta))
        for numero, pagina in enumerate(lector.pages, start=1):
            texto = limpiar_texto(pagina.extract_text() or "")
            if not texto:
                print(f"Aviso: la página {numero} no tiene texto (¿está escaneada?).")
                continue
            paginas.append({"texto": texto, "archivo": ruta.name, "pagina": numero})

    elif extension in (".md", ".txt"):
        texto = limpiar_texto(ruta.read_text(encoding="utf-8"))
        if texto:
            paginas.append({"texto": texto, "archivo": ruta.name, "pagina": 1})

    else:
        raise ValueError(f"Formato no soportado: {extension}. Usa .pdf, .md o .txt")

    return paginas