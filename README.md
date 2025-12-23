

1. Abre el folder donde está ubicado el proyecto.

cd gui_pdf_image_tool 

2. Crea el folder .venv proyecto.

py -m venv .venv 

3. Activa el entorno para el proyecto 

.\.venv\Scripts\Activate.ps1

4. Primero instala o da upgrade pip (Package Installer Python).

pip install --upgrate pip 

5. Instala las librerias pymupdf, pillow & im2pd2.

pip install pymupdf pillow im2pdf

6. Genera un archivo con todas las librerias de Python y versiones.

pip freeze > requirements.txt 
