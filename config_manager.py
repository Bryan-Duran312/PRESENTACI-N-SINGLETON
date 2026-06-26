# config_manager.py
class ConfigurationManager: # Le faltaban los :
    _instance = None

    def __new__(cls, *args, **kwargs):
        """
        Garantiza que solo exista una instancia en memoria.
        Si ya existe, la devuelve; si no, la crea.
        """
        if cls._instance is None:
            cls._instance = super(ConfigurationManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    # ERROR DE SINTAXIS
    def __init__(self):
        """
        Inicializa las configuraciones por defecto solo la primera vez.
        """
        if self._initialized:
             return
        

        # Diccionario simulando datos en memoria (sin Base de Datos)
        self.settings = {
            "theme": "dark",
            "language": "es",  # FALTA UNA COMA
            "version": "1.0.0",
            "debug_mode": True,  
        }
        self._initialized = True  # ERROR DE SAGRÍA
        print("[✔] Configuración del sistema cargada en memoria por PRIMERA VEZ.")

    def get_setting(self, key: str):  # ERROR DE SINTAXIS en el key
        """Devuelve un ajuste específico."""
        return self.settings.get(key, "Ajuste no encontrado")

    def update_setting(self, key: str, value):
        """Modifica un ajuste en tiempo de ejecución de forma centralizada."""
        self.settings[key] = value  # FALTABA EL SELF
        print(f"[⚙] Ajuste modificado centralmente -> {key}: {value}")
