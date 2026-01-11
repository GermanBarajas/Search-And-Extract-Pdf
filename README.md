# 📄 Smart PDF Page Extractor

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Una herramienta de automatización en Python diseñada para buscar palabras clave o nombres dentro de archivos PDF y extraer automáticamente las páginas correspondientes a un nuevo documento.

A diferencia de los extractores básicos, este proyecto utiliza **pdfplumber** para una lectura de texto de alta precisión, permitiendo encontrar coincidencias incluso en layouts complejos o tablas.

## ✨ Características

* **Detección Automática de Archivos:** El script lista todos los archivos `.pdf` en la carpeta raíz para que solo tengas que seleccionar el número.
* **Búsqueda Inteligente:** Normaliza tildes, mayúsculas y espacios para asegurar que las coincidencias se encuentren sin importar el formato.
* **Extracción de Alta Fidelidad:** Conserva la calidad original de la página (imágenes, enlaces y formato) al exportar.
* **Modo Diagnóstico:** Si un archivo no es legible, el script te muestra lo que la computadora "ve" para ayudarte a depurar.

## 🛠️ Requisitos Técnicos

El proyecto requiere dos librerías principales:
1.  `pdfplumber`: Para la búsqueda de texto con precisión quirúrgica.
2.  `PyPDF2`: Para la reconstrucción y escritura eficiente del nuevo archivo.



## 🚀 Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/smart-pdf-extractor.git](https://github.com/tu-usuario/smart-pdf-extractor.git)
   cd smart-pdf-extractor