import yaml


def cargar_config(ruta="config.yaml"):
    with open(ruta, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)