# 📊 Auditoría Tarifaria IBG

Sistema modular para auditar facturas de transportistas contra tarifas contractuales. Diseñado para validar diferencias entre lo facturado y lo esperado según tarifas.

## ✨ Características

- ✅ **Análisis por transportista**: Cada transportista tiene su propia lógica
- ✅ **Procesamiento modular**: Estructura escalable y mantenible
- ✅ **Reportes automáticos**: Excel con resumen, detalle y diferencias
- ✅ **Validaciones inteligentes**: Detección automática de errores y anomalías
- ✅ **Interfaz web**: Streamlit para carga y visualización

## 🚀 Inicio Rápido

### 1. Instalación

```bash
# Clonar repositorio
cd audit_app

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación

```bash
streamlit run app.py
```

La app se abrirá en `http://localhost:8501`

### 3. Flujo de uso

1. **Seleccionar transportista** (Sidebar)
2. **Seleccionar mes de auditoría** (Sidebar)
3. **Cargar archivos**:
   - Tarifas contractuales (PDF/XLSX)
   - Factura PDF
   - Desglose factura (XLSX)
   - Expediciones (XLSX) - Opcional
4. **Procesar auditoría** → Se generan resultados
5. **Descargar Excel** con todos los datos

---

## 📋 Transportistas Soportados

### ✅ SEUR (Implementado v1.0)
- Lectura de tarifas PDF/XLSX
- Extracción de factura PDF
- Procesamiento de desglose Excel
- Cálculo de costes esperados
- Generación de reportes

**Archivos esperados:**
- `tarifa_SEUR_nacional_*.pdf` o XLSX
- `factura_SEUR_*.pdf`
- `desglose_SEUR_*.xlsx`
- `expediciones_*.xlsx` (opcional)

### 🔄 GLS (Planeado)
### 🔄 CTT (Planeado)
### 🔄 SPRING (Planeado)
### 🔄 CORREOS (Planeado)
### 🔄 ASENDIA (Planeado)
### 🔄 INPOST (Planeado)

---

## 📁 Estructura del Proyecto

```
audit_app/
├── app.py                          # Aplicación principal Streamlit
├── requirements.txt                # Dependencias
├── README.md
│
└── src/
    ├── config/
    │   └── app_config.py          # Configuración central
    │
    ├── utils/
    │   ├── logger.py              # Sistema de logging
    │   ├── file_manager.py        # Gestión de archivos
    │   └── excel_exporter.py      # Exportador a Excel
    │
    ├── processors/
    │   ├── seur_processor.py      # Procesador SEUR
    │   ├── gls_processor.py       # Procesador GLS (futuro)
    │   └── ...
    │
    ├── extractors/                 # Extractores por transportista
    │   ├── seur_extractor.py
    │   └── ...
    │
    ├── parsers/                    # Parsers de datos
    │   ├── seur_parser.py
    │   └── ...
    │
    └── validators/                 # Validadores
        └── ...
```

---

## 🔧 Configuración

Editar `src/config/app_config.py` para:
- Tolerancias de auditoría
- Mapeos de servicios
- Datos de transportistas

**Tolerancias actuales:**
- Redondeo: ≤ 0.02 €
- Revisar: ≤ 1%
- Crítico: > 5 €

---

## 📊 Formato de Salida

### Excel generado contiene:

1. **Resumen**
   - Métricas principales
   - Total facturado vs esperado
   - Diferencia €/%

2. **Detalle**
   - Línea a línea de factura
   - Cálculos
   - Estados

3. **Diferencias**
   - Solo líneas con deviaciones
   - Ordenadas por importe

4. **Errores**
   - Tarifas no localizadas
   - Problemas de mapping

5. **Control**
   - Validaciones
   - Tolerancias aplicadas

---

## 🔐 Validaciones

La app valida automáticamente:
- ✅ Cuadre de desglose vs factura PDF
- ✅ Existencia de tarifas aplicables
- ✅ Normalización de servicios
- ✅ Cálculo correcto de peso tarifable
- ✅ Redondeos y tolerancias

---

## 📝 Estados de Auditoría

| Estado | Significado |
|--------|------------|
| ✅ OK | Coincide perfectamente |
| ✅ OK_REDONDEO | Diferencia ≤ 0.02 € |
| ⚠️ REVISAR | Diferencia > 0.02 € pero ≤ 1% |
| ❌ ERROR_TARIFA | Diferencia > 1% |
| ❌ TARIFA_NO_LOCALIZADA | No existe tarifa aplicable |
| 🔴 ERROR_CRITICO | Diferencia > 5 € |

---

## 🐛 Troubleshooting

### Error: "Columnas faltantes"
→ Verificar que el desglose Excel tiene las columnas esperadas

### Error: "Tarifas no localizadas"
→ Revisar mapping de servicios en config

### Error al abrir PDF
→ Asegurar que el PDF no está corrupto y es extractable

---

## 📞 Contacto & Soporte

- **Autor**: IBG
- **Versión**: 1.0.0
- **Mantenimiento**: Configurado en `app_config.py`

---

## 📚 Documentación Técnica

Ver archivos CODEX_*_AUDITORIA_v1_0.md en el directorio raíz para especificaciones detalladas de cada transportista.

---

## 🔄 Roadmap

- [x] Framework base Streamlit
- [x] Procesador SEUR v1.0
- [ ] Procesador GLS
- [ ] Procesador CTT
- [ ] Procesador SPRING
- [ ] Procesador CORREOS
- [ ] Procesador ASENDIA
- [ ] Procesador INPOST
- [ ] API REST
- [ ] Autenticación y roles
- [ ] Base de datos histórica
- [ ] Dashboard analytics

---

**Licencia**: Uso interno IBG. © 2026
