# main.py
import os
import webbrowser
from config_manager import ConfigurationManager
from modules import UserInterfaceModule, SecurityModule

if __name__ == "__main__":
    # 1. Inicialización de componentes
    config_principal = ConfigurationManager()
    ui = UserInterfaceModule()
    seguridad = SecurityModule()

    # Captura de datos iniciales
    lang_inicial = config_principal.get_setting('language')
    theme_inicial = config_principal.get_setting('theme')
    debug_inicial = config_principal.get_setting('debug_mode')

    # 2. Modificación en tiempo de ejecución (Demostración)
    config_principal.update_setting("language", "en")
    config_principal.update_setting("debug_mode", False)

    # Captura de datos finales
    lang_final = config_principal.get_setting('language')
    debug_final = config_principal.get_setting('debug_mode')

    # 3. Verificación de memoria
    id_principal = id(config_principal)
    id_ui = id(ui.config)
    id_seguridad = id(seguridad.config)
    match_memoria = id_principal == id_ui == id_seguridad

    # =====================================================================
    # GENERACIÓN DEL ARCHIVO HTML + CSS ELEGANTE PARA GOOGLE
    # =====================================================================
    html_content = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Demostración Patrón Singleton</title>
        <style>
            :root {{
                --bg-color: #0d1117;
                --card-bg: #161b22;
                --text-color: #c9d1d9;
                --accent-blue: #58a6ff;
                --accent-green: #2ea44f;
                --accent-orange: #f0883e;
                --border-color: #30363d;
            }}
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: var(--bg-color);
                color: var(--text-color);
                margin: 0;
                padding: 40px 20px;
                display: flex;
                flex-direction: column;
                align-items: center;
            }}
            .container {{
                max-width: 900px;
                width: 100%;
            }}
            h1 {{
                color: white;
                text-align: center;
                margin-bottom: 30px;
                font-size: 2.5rem;
            }}
            h1 span {{
                color: var(--accent-blue);
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .card {{
                background-color: var(--card-bg);
                border: 1px solid var(--border-color);
                border-radius: 12px;
                padding: 24px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.3);
                transition: transform 0.2s;
            }}
            .card:hover {{
                transform: translateY(-5px);
                border-color: var(--accent-blue);
            }}
            .card h3 {{
                margin-top: 0;
                color: white;
                border-bottom: 2px solid var(--border-color);
                padding-bottom: 10px;
            }}
            .status {{
                font-weight: bold;
                padding: 4px 8px;
                border-radius: 4px;
                font-size: 0.9rem;
            }}
            .status.success {{ background-color: rgba(46, 164, 79, 0.2); color: #7ee787; }}
            .status.warning {{ background-color: rgba(240, 136, 62, 0.2); color: #ffa26b; }}
            .memory-box {{
                background: #1f242c;
                padding: 15px;
                border-radius: 8px;
                font-family: 'Courier New', Courier, monospace;
                font-size: 1.1rem;
                color: #ff79c6;
                text-align: center;
                border: 1px dashed var(--accent-blue);
            }}
            .badge-check {{
                text-align: center;
                font-size: 1.5rem;
                color: #7ee787;
                margin-top: 15px;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Proyecto: Patrón <span>Singleton</span></h1>
            
            <div class="grid">
                <div class="card">
                    <h3>Paso 1: Estado Inicial</h3>
                    <p><strong>Idioma:</strong> {lang_inicial} (Español)</p>
                    <p><strong>Tema Visual:</strong> {theme_inicial}</p>
                    <p><strong>Modo Debug:</strong> <span class="status warning">ACTIVO ({debug_inicial})</span></p>
                </div>

                <div class="card">
                    <h3>Paso 2: Cambio en Caliente</h3>
                    <p>Se modificaron los atributos desde el hilo principal del programa.</p>
                    <p><strong>Nuevo Idioma:</strong> {lang_final} (Inglés)</p>
                    <p><strong>Modo Debug:</strong> <span class="status success">INACTIVO ({debug_final})</span></p>
                </div>

                <div class="card">
                    <h3>Paso 3: Impacto Compartido</h3>
                    <p>El Módulo de UI y Seguridad actualizaron sus datos instantáneamente sin recibir nuevas variables.</p>
                    <p><span class="status success">Sincronización Exitosa</span></p>
                </div>
            </div>

            <div class="card" style="grid-column: 1 / -1;">
                <h3>Paso 4: Verificación Física de Memoria RAM (ID del Objeto)</h3>
                <p>Dirección asignada por Python para cada módulo invocado:</p>
                <div class="grid" style="grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 15px;">
                    <div>
                        <p style="text-align:center; margin-bottom:5px;"><b>ID Principal</b></p>
                        <div class="memory-box">{id_principal}</div>
                    </div>
                    <div>
                        <p style="text-align:center; margin-bottom:5px;"><b>ID Módulo UI</b></p>
                        <div class="memory-box">{id_ui}</div>
                    </div>
                    <div>
                        <p style="text-align:center; margin-bottom:5px;"><b>ID Seguridad</b></p>
                        <div class="memory-box">{id_seguridad}</div>
                    </div>
                </div>
                <div class="badge-check">
                    ✔ ¿Apuntan al mismo objeto?: {"SÍ (Las 3 direcciones son idénticas)" if match_memoria else "NO"}
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    # Guardar el archivo HTML en la carpeta del proyecto
    file_path = os.path.abspath("resultado_singleton.html")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Abrir el archivo automáticamente en Google Chrome / Navegador predeterminado
    print("\n[✔] ¡Éxito! Generando interfaz elegante y abriendo en Google...")
    webbrowser.open(f"file://{file_path}")