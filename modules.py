# modules.py
from config_manager import ConfigurationManager # error de sintaxis 

class UserInterfaceModule:
    def __init__(self):
        # Accedemos al Singleton (no crea un objeto nuevo, reutiliza la instancia)
        self.config = ConfigurationManager()

    def render_ui(self): # FALTAN LOS : 
        print("\n--- [Módulo UI] Renderizando Interfaz de Usuario ---")
        print(f"Aplicando idioma: {self.config.get_setting('language')}")
        print(f"Aplicando tema visual: {self.config.get_setting('theme')}") # FALTAN LAS COMIILLAS EN 'THEME'


class SecurityModule: # FALTABA EL :
    def __init__(self):
        # Accedemos exactamente a la misma instancia en memoria
        self.config = ConfigurationManager() # LO ESTA COMPARANDO 

    def check_permissions(self):
        print("\n--- [Módulo Seguridad] Verificando Entorno ---")
        if self.config.get_setting("debug_mode"): #ERROR SINTAXIS
            print("⚠ Alerta: El modo depuración está ACTIVO. Permisos relajados.")
        else:
            print("🔒 Seguridad máxima activada.") # ERROR DE SANGRÍA