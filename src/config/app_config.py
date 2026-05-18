"""
Configuración central de la aplicación de auditoría
"""

APP_CONFIG = {
    "version": "1.0.0",
    "app_name": "Auditoría Tarifaria IBG",
    "debug": True,
    "log_level": "INFO",
    "tolerances": {
        "redondeo": 0.02,  # €
        "revisar": 0.01,   # %
        "critico": 5.00    # €
    }
}

TRANSPORTISTAS_CONFIG = {
    "SEUR": {
        "nombre": "SEUR",
        "nif": "A03176864",
        "contacto": "facturacion.alicante@seur.net",
        "required_files": ["tariff", "invoice", "detail"],  # expeditions es opcional
        "optional_files": ["expeditions"],
        "parser_class": "SEURParser",
        "processor_class": "SEURProcessor",
        "servicios": {
            "S-24": "SEUR 24h",
            "S-13": "SEUR 13h",
            "S-12": "SEUR 12h",
            "S-10": "SEUR 10h",
            "S-1": "SEUR 1 día"
        }
    },
    "GLS": {
        "nombre": "GLS Spain",
        "nif": "TBD",
        "required_files": ["tariff", "invoice", "detail"],
        "optional_files": ["expeditions"],
        "parser_class": "GLSParser",
        "processor_class": "GLSProcessor",
        "servicios": {
            "EuroBusinessParcel": "Euroffice International",
            "SmallParcel": "Small Parcel"
        }
    },
    "CTT": {
        "nombre": "CTT Express",
        "nif": "W1000101D",
        "required_files": ["tariff", "invoice", "detail"],
        "optional_files": ["expeditions"],
        "parser_class": "CTTParser",
        "processor_class": "CTTProcessor",
        "divisiones": {
            "GOLD": "CTT GOLD",
            "BLACK": "CTT BLACK",
            "WHITE": "CTT WHITE"
        }
    },
    "SPRING": {
        "nombre": "Spring Global",
        "nif": "B82759200",
        "required_files": ["tariff", "invoice", "detail"],
        "optional_files": ["expeditions"],
        "parser_class": "SPRINGParser",
        "processor_class": "SPRINGProcessor"
    },
    "CORREOS": {
        "nombre": "Correos",
        "required_files": ["tariff", "detail"],
        "optional_files": ["invoice", "expeditions"],
        "parser_class": "CorreosParser",
        "processor_class": "CorreosProcessor"
    },
    "ASENDIA": {
        "nombre": "Asendia",
        "required_files": ["tariff"],
        "optional_files": ["invoice", "detail", "expeditions"],
        "parser_class": "AsendiaParser",
        "processor_class": "AsendiaProcessor"
    },
    "INPOST": {
        "nombre": "InPost",
        "required_files": ["tariff"],
        "optional_files": ["invoice", "detail", "expeditions"],
        "parser_class": "InPostParser",
        "processor_class": "InPostProcessor"
    }
}

# Mapeo de estados de auditoría
AUDIT_STATES = {
    "OK": "✅ Coincide",
    "OK_REDONDEO": "✅ Redondeo",
    "REVISAR": "⚠️ Revisar",
    "ERROR_TARIFA": "❌ Error tarifa",
    "ERROR_PESO": "❌ Error peso",
    "ERROR_SERVICIO": "❌ Error servicio",
    "ERROR_SUPLEMENTO": "❌ Error suplemento",
    "TARIFA_NO_LOCALIZADA": "❌ Tarifa no encontrada",
    "ERROR_CRITICO": "🔴 Error crítico"
}

# Colores para estados
STATE_COLORS = {
    "OK": "#2ca02c",
    "OK_REDONDEO": "#2ca02c",
    "REVISAR": "#ff7f0e",
    "ERROR_TARIFA": "#d62728",
    "ERROR_PESO": "#d62728",
    "ERROR_SERVICIO": "#d62728",
    "ERROR_SUPLEMENTO": "#d62728",
    "TARIFA_NO_LOCALIZADA": "#d62728",
    "ERROR_CRITICO": "#8b0000"
}
