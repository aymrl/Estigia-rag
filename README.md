# Estigia-rag

Prototipo de RAG del Departamento de IA de Pluton UPV.

Lee un documento técnico, lo trocea, lo indexa y, al hacerle una pregunta, recupera los fragmentos más parecidos y pide a un modelo local que redacte la respuesta citando archivo y página.

- Sin LangChain: cada fase es un archivo pequeño de `rag/`.
- Independiente del documento: cambiar el PDF no obliga a tocar código ni configuración.
- Es un prototipo, no un sistema de producción. Aún no está verificado en la CM5.

## Requisitos

- Python 3 (probado en Windows con Anaconda).
- Las librerías de `requirements.txt`.
- Para generar respuestas: [Ollama](https://ollama.com) abierto y el modelo descargado con `ollama pull gemma3:1b`. Sin Ollama se puede usar `--sin-modelo` y solo se muestran los fragmentos recuperados.
- Internet la primera vez: se descarga el modelo de embeddings (unos 470 MB).

## Instalación

```
pip install -r requirements.txt
```

## Documentos

Los PDFs no están en el repositorio. Descárgalos del Drive de Pluton UPV y ponlos en la carpeta `data/`:

- `Design_Book_of_Estigia.pdf`: documento por defecto (`documento.ruta` en `config.yaml`).
- `FYS-Design-Booster_Proposal_Estigia.pdf`: documento de la prueba de independencia.

También se leen archivos `.md` y `.txt`.

## Uso

Construir el índice con el documento del `config.yaml`:

```
python ingest.py
```

Construir el índice con otro documento (borra el anterior y lo reconstruye desde cero):

```
python ingest.py --doc data/otro_documento.pdf
```

Hacer preguntas, en modo conversación o con una pregunta suelta:

```
python ask.py
python ask.py --pregunta "What is the inclination range of the orbit?"
```

Opciones de `ask.py`:

- `--ver-trozos`: muestra el texto completo de los fragmentos recuperados.
- `--sin-modelo`: solo busca fragmentos, sin generar respuesta.

Si cambias el modelo de embeddings en `config.yaml` y no reconstruyes el índice, `ask.py` lo avisa.

## Configuración (`config.yaml`)

| Ajuste | Para qué sirve |
|---|---|
| `documento.ruta` | Documento por defecto |
| `troceado.chunk_size`, `chunk_overlap` | Tamaño del trozo y solapamiento, en caracteres |
| `embeddings.modelo`, `prefijo_pregunta`, `prefijo_trozo` | Modelo de embeddings y prefijos que necesita |
| `indice.ruta_bd`, `nombre_coleccion` | Dónde se guarda la base de datos |
| `recuperacion.top_k` | Cuántos fragmentos se devuelven |
| `generacion.modelo`, `url`, `temperatura`, `max_tokens`, `prompt` | Modelo de Ollama y plantilla del prompt |

## Estructura

```
config.yaml      ajustes
ingest.py        reconstruye el índice
ask.py           hace preguntas
rag/
  config.py      lee el yaml
  loader.py      lee y limpia el documento
  chunker.py     corta en trozos
  embedder.py    convierte textos en vectores
  store.py       base de datos de vectores (chromadb)
  retriever.py   busca los trozos más parecidos
  generator.py   pide la respuesta a Ollama
```

## Notas

- El índice (`indice_db/`) no se sube al repositorio: se reconstruye en cada máquina con `python ingest.py`.
- Los tiempos medidos en un PC no valen para la CM5.
- Limitaciones conocidas, decisiones y resultados de las pruebas: documentación en el Drive del departamento.
