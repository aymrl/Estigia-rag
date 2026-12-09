def trocear(paginas, chunk_size, chunk_overlap):
    if chunk_overlap >= chunk_size // 2:
        raise ValueError("chunk_overlap debe ser menor que la mitad de chunk_size")

    trozos = []
    for pagina in paginas:
        texto = pagina["texto"]
        inicio = 0

        while inicio < len(texto):
            fin = min(inicio + chunk_size, len(texto))

            # Si no es el último trozo, intentamos cortar en un salto de línea o final de frase
            if fin < len(texto):
                corte = max(texto.rfind("\n", inicio, fin), texto.rfind(". ", inicio, fin))
                if corte > inicio + chunk_size // 2:
                    fin = corte + 1

            fragmento = texto[inicio:fin].strip()
            if fragmento:
                trozos.append({
                    "texto": fragmento,
                    "archivo": pagina["archivo"],
                    "pagina": pagina["pagina"],
                    "trozo": len(trozos) + 1,
                })

            if fin >= len(texto):
                break
            inicio = max(fin - chunk_overlap, inicio + 1)

    return trozos