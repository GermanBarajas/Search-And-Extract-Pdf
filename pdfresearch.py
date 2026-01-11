import pdfplumber
import PyPDF2
import os

def buscar_robusto():
    print("--- 📄 PDF EXTRACTOR PRO (pdfplumber) ---")
    
    archivos = [f for f in os.listdir('.') if f.endswith('.pdf')]
    if not archivos:
        print("No hay archivos PDF en esta carpeta.")
        return

    for i, archivo in enumerate(archivos, 1):
        print(f"{i}. {archivo}")
    
    seleccion = int(input("\nSelecciona el número del archivo: ")) - 1
    archivo_entrada = archivos[seleccion]
    termino_buscado = input("Texto exacto a buscar: ").strip().lower()

    paginas_encontradas = []

    # PASO 1: Buscar con pdfplumber (más preciso)
    with pdfplumber.open(archivo_entrada) as pdf:
        print(f"Analizando {len(pdf.pages)} páginas...")
        for i, pagina in enumerate(pdf.pages):
            texto = pagina.extract_text()
            
            if texto:
                # Limpieza básica para evitar fallos por saltos de línea
                texto_limpio = " ".join(texto.split()).lower()
                
                if termino_buscado in texto_limpio:
                    print(f"✅ ¡Encontrado en página {i+1}!")
                    paginas_encontradas.append(i)
            else:
                print(f"⚠️ Advertencia: La página {i+1} parece no tener texto legible.")

    # PASO 2: Si hubo éxito, extraer las páginas con PyPDF2
    if paginas_encontradas:
        reader = PyPDF2.PdfReader(archivo_entrada)
        writer = PyPDF2.PdfWriter()
        
        for num_pag in paginas_encontradas:
            writer.add_page(reader.pages[num_pag])
        
        nombre_salida = f"resultado_{termino_buscado.replace(' ', '_')}.pdf"
        with open(nombre_salida, "wb") as f:
            writer.write(f)
        print(f"\n✨ Proceso completado. Archivo creado: {nombre_salida}")
    else:
        print("\n❌ Sigue sin encontrarse. Realizando diagnóstico final...")
        diagnosticar_pdf(archivo_entrada)

def diagnosticar_pdf(ruta):
    """Muestra qué es lo que la computadora 've' en la primera página."""
    with pdfplumber.open(ruta) as pdf:
        primera_página = pdf.pages[0].extract_text()
        print("\n--- DIAGNÓSTICO (Primeros 200 caracteres leídos) ---")
        if primera_página:
            print(f"'{primera_página[:200]}...'")
        else:
            print("LA COMPUTADORA VE LA PÁGINA VACÍA. Es probable que sea una imagen (OCR necesario).")

if __name__ == "__main__":
    buscar_robusto()