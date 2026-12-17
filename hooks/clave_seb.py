"""Clave de la sección SEB (level seb) como TEXTO.

La clave de SEB es solo numérica (8841) y el !ENV de mkdocs.yml la convertiría en número,
lo que rompe el cifrado. Este hook se ejecuta antes que encryptcontent y la pone como texto
a partir de la variable de entorno PASS_SEB. Si no está definida (vista previa en local),
usa "local".
"""
import os

from mkdocs.plugins import event_priority


@event_priority(100)  # antes que el plugin encryptcontent
def on_config(config, **kwargs):
    plugin = config.plugins.get("encryptcontent")
    if plugin is not None:
        clave = os.environ.get("PASS_SEB", "").strip() or "local"
        plugin.config["password_inventory"]["seb"] = str(clave)
    return config
