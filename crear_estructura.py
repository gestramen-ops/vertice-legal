# Script de automatización: Creación de Árbol de Carpetas del Sistema Enjambre
# Especialista #20 (Organización de Archivos) y Especialista #21 (Automatización)

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

FOLDERS = [
    # 01. Vertical Inmobiliaria
    "01_Inmobiliaria/01_Vivienda_Diaspora/Campanas",
    "01_Inmobiliaria/01_Vivienda_Diaspora/Recursos_Legales",
    "01_Inmobiliaria/02_Vivienda_Naturales_Vzla/Campanas",
    "01_Inmobiliaria/03_Inversion_Empresas/Campanas",
    "01_Inmobiliaria/03_Inversion_Empresas/Fichas_Tecnicas",

    # 02. Vertical Sucesiones
    "02_Sucesiones/01_Diaspora_Herederos/Campanas",
    "02_Sucesiones/01_Diaspora_Herederos/Poderes_y_Apostillas",
    "02_Sucesiones/02_Sucesiones_Nacionales/Declaracion_SENIAT",
    "02_Sucesiones/02_Sucesiones_Nacionales/Solvencias_y_Registro",
    "02_Sucesiones/03_Inmuebles_Sucesorales_Venta/Saneamiento",

    # 03. YouTube & Video Largo / Shorts
    "03_YouTube/01_Videos_Largos/Guiones",
    "03_YouTube/01_Videos_Largos/Miniaturas",
    "03_YouTube/01_Videos_Largos/Descripciones_SEO",
    "03_YouTube/02_Shorts/Guiones",
    "03_YouTube/02_Shorts/Miniaturas",
    "03_YouTube/03_Recursos_Edicion/B_Roll",

    # 04. Google Business Profile (GBP)
    "04_Google_Business_Profile/01_Videos_GBP_30s/Guiones",
    "04_Google_Business_Profile/01_Videos_GBP_30s/Renders_Optimizados",
    "04_Google_Business_Profile/02_Publicaciones_Semanales",
    "04_Google_Business_Profile/03_Fotos_Inmuebles_Zonas",
    "04_Google_Business_Profile/04_Q&A_Frecuentes",
    "04_Google_Business_Profile/05_Resenas_y_Protocolos",

    # 05. Landing Pages GitHub
    "05_Landing_Pages_GitHub/01_Vivienda_Diaspora/assets/css",
    "05_Landing_Pages_GitHub/01_Vivienda_Diaspora/assets/js",
    "05_Landing_Pages_GitHub/01_Vivienda_Diaspora/assets/img",
    "05_Landing_Pages_GitHub/02_Sucesiones_Legales/assets/css",
    "05_Landing_Pages_GitHub/02_Sucesiones_Legales/assets/js",
    "05_Landing_Pages_GitHub/02_Sucesiones_Legales/assets/img",
    "05_Landing_Pages_GitHub/03_Inversionistas/assets/css",
    "05_Landing_Pages_GitHub/03_Inversionistas/assets/js",
    "05_Landing_Pages_GitHub/03_Inversionistas/assets/img",

    # 06. Analítica y Trazabilidad UTM
    "06_Analitica_UTM/Matrices_UTM",
    "06_Analitica_UTM/Reportes_Conversion",
    "06_Analitica_UTM/Auditorias_GSC",

    # 07. Avatares Hiperrealistas y Medios
    "07_Avatares_y_Media/01_Fichas_Identidad",
    "07_Avatares_y_Media/02_Seeds_y_Referencias_Visuales",
    "07_Avatares_y_Media/03_Perfiles_de_Voz",
    "07_Avatares_y_Media/04_Prompts_Maestros_Fallback",

    # 08. Plantillas, Scripts y Automatización
    "08_Plantillas_y_Scripts/01_PowerShell",
    "08_Plantillas_y_Scripts/02_Python",
    "08_Plantillas_y_Scripts/03_Plantillas_Copywriting",
    "08_Plantillas_y_Scripts/04_Checklists_Auditoria"
]

def main():
    print(f"[*] Creando arquitectura de carpetas en: {BASE_DIR}")
    for folder in FOLDERS:
        path = BASE_DIR / folder
        path.mkdir(parents=True, exist_ok=True)
        # Crear un archivo .gitkeep para persistencia en repositorios
        gitkeep = path / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.touch()
    
    print("[+] Estructura creada con éxito. Total directorios generados:", len(FOLDERS))

if __name__ == "__main__":
    main()
