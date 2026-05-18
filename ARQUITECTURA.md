# 🏗️ Arquitectura Técnica - Auditoría Tarifaria IBG

## Visión General

Sistema modular de auditoría de facturas de transportistas. Cada transportista es completamente independiente, pero comparten una infraestructura común.

```
┌─────────────────────────────────────────────────────────────┐
│                  APP.PY (STREAMLIT INTERFAZ)                │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┬─────────────┐
        │              │              │             │
        ↓              ↓              ↓             ↓
    ┌────────┐   ┌────────┐   ┌───────────┐  ┌─────────┐
    │ SEUR   │   │  GLS   │   │   CTT     │  │ SPRING  │
    │PROC.   │   │ PROC.  │   │ PROC.     │  │ PROC.   │
    └────────┘   └────────┘   └───────────┘  └─────────┘
        │              │              │             │
        └──────────────┼──────────────┴─────────────┘
                       │
        ┌──────────────┴──────────────┐
        │                             │
        ↓                             ↓
    ┌──────────────────┐      ┌──────────────┐
    │  UTILS COMUNES   │      │CONFIG/MAPS   │
    ├──────────────────┤      ├──────────────┤
    │ • logger.py      │      │ app_config   │
    │ • file_manager   │      │ tolerances   │
    │ • excel_exporter │      │ carrier_cfg  │
    └──────────────────┘      └──────────────┘
```

---

## 📦 Componentes Principales

### 1. **app.py** (Punto de entrada)
- Interfaz Streamlit
- Gestión de sesiones
- Flujo de carga de archivos
- Visualización de resultados

**Responsabilidades:**
```python
✓ render_header()          # Encabezado UI
✓ render_sidebar()         # Selección transportista/mes
✓ render_file_upload()     # Panel de carga
✓ validate_files()         # Validar archivos requeridos
✓ process_audit()          # Orquestar procesamiento
✓ render_results()         # Mostrar resultados
```

---

### 2. **Procesadores** (src/processors/)

Cada transportista tiene un procesador independiente.

#### Ejemplo: SEURProcessor

```python
class SEURProcessor:
    def __init__(self, tariff_file, invoice_file, detail_file, expeditions_file):
        # Guardar referencias
        
    def process(self):
        # Paso 1: Leer desglose
        # Paso 2: Validar factura PDF
        # Paso 3: Leer tarifas
        # Paso 4: Leer expediciones (opt)
        # Paso 5: Normalizar datos
        # Paso 6: Calcular costes esperados
        # Paso 7: Generar resultados
        # → return result_dict
```

**Métodos clave:**
```python
_read_invoice_detail()      # Excel de desglose → DataFrame
_extract_invoice_pdf()      # PDF → metadatos
_validate_invoice_totals()  # Validación cuadre
_read_tariffs()            # Leer tarifas PDF/XLSX
_normalize_detail()        # Normalizar servicios, pesos
_calculate_expected_costs() # Calcular coste esperado
_generate_audit_result()   # Componer resultado final
_classify_state()          # Clasificar estado (OK/ERROR/etc)
```

---

### 3. **Utilidades Comunes** (src/utils/)

#### logger.py
```python
setup_logger(name, log_file=None)
# → Logger configurado con timestamps y niveles
```

#### file_manager.py
```python
class FileManager:
    save_uploaded_file(uploaded_file, carrier, file_type)
    get_output_path(carrier, file_extension)
    cleanup_old_files(days=7)
```

#### excel_exporter.py
```python
class AuditExporter:
    generate_excel(result, carrier)
    # → Genera workbook con múltiples hojas
    
    _create_summary_sheet()      # Resumen ejecutivo
    _create_detail_sheet()       # Línea a línea
    _create_differences_sheet()  # Solo diferencias
    _create_errors_sheet()       # Tarifas no encontradas
    _create_control_sheet()      # Validaciones
```

---

### 4. **Configuración Centralizada** (src/config/)

```python
APP_CONFIG = {
    "version": "1.0.0",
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
        "required_files": ["tariff", "invoice", "detail"],
        "processor_class": "SEURProcessor",
        "servicios": {...}
    },
    ...
}

AUDIT_STATES = {
    "OK": "✅ Coincide",
    "ERROR_TARIFA": "❌ Error tarifa",
    ...
}
```

---

## 🔄 Flujo de Procesamiento SEUR

```
ENTRADA: 3 archivos (tariff, invoice, detail)
   │
   ├─→ 1. Leer desglose XLSX
   │      └─→ 40 líneas cargadas
   │
   ├─→ 2. Validar factura PDF
   │      └─→ Verificar cuadre totales
   │
   ├─→ 3. Leer tarifas
   │      └─→ Crear DataFrame tarifas
   │
   ├─→ 4. Normalizar (para cada línea)
   │      ├─→ Servicio: S-24 → normalizado
   │      ├─→ Peso: max(real, volumétrico)
   │      └─→ Tramo: aplicar superior
   │
   ├─→ 5. Calcular esperado (para cada línea)
   │      ├─→ Buscar en tabla tarifas
   │      ├─→ Si encontrada: usar tarifa
   │      └─→ Si no: marcar TARIFA_NO_LOCALIZADA
   │
   ├─→ 6. Comparar
   │      ├─→ diferencia_eur = facturado - esperado
   │      ├─→ diferencia_pct = (diferencia / esperado) * 100
   │      └─→ Clasificar estado (OK/REVISAR/ERROR)
   │
   └─→ SALIDA: DataFrame + resumen + diferencias
```

**Ejemplo línea 1:**
```
Entrada:
  Nº Exp: 1920022
  Servicio: S-24
  Peso: 11,550 kg
  Facturado: 5,36 €

Normalización:
  Servicio normalizado: S-24
  Peso tarifable: 11,550 kg
  Tramo: 15 kg (superior)

Búsqueda tarifa:
  Tabla: servicio=S-24, peso≤15kg
  → Encontrada: 5,36 €

Comparación:
  Facturado: 5,36 €
  Esperado: 5,36 €
  Diferencia: 0,00 €
  Estado: ✅ OK
```

---

## 📊 Estructura de Datos

### INPUT: Desglose Factura SEUR (XLSX)

```python
DataFrame columns (68 columnas):
├─ Identificadores
│  ├─ Codigo Cliente
│  ├─ Numero Factura
│  ├─ Numero Linea
│  └─ Numero Expedicion
├─ Fechas
│  ├─ Fecha Factura
│  ├─ Fecha Servicio
│  └─ Fecha Exp
├─ Origen/Destino
│  ├─ Origen / Destino
│  ├─ C. Postal Remitente / Destinatario
│  └─ Poblacion / Nombre
├─ Servicio
│  ├─ Servicio
│  ├─ Producto
│  ├─ Nombre Completo Servicio/Producto
│  └─ Claves Expedicion (A, B, C, etc)
├─ Peso
│  ├─ Peso (real)
│  ├─ Peso Volumetrico
│  └─ Dimensiones (Ancho, Alto, Largo)
└─ Importes
   ├─ Importe facturado (sin impuestos)
   ├─ Portes
   ├─ Reexpedicion Especial
   ├─ Gestion Reembolso
   ├─ Seguro
   ├─ Cargo Combustible
   └─ ... (otros suplementos)
```

### INTERNAL: DataFrame Normalizado

```python
Columnas originales + Añadidas:
├─ servicio_normalizado      # Mapeo S-24 → "SEUR 24h"
├─ peso_volumetrico_kg      # Cálculado si falta
├─ peso_tarifable_kg        # max(peso, peso_vol)
├─ tramo_aplicado           # Ej: 15 kg
├─ tarifa_esperada          # €
├─ estado_calculo           # OK / TARIFA_NO_LOCALIZADA
├─ importe_facturado        # De columna original
├─ diferencia_eur           # facturado - esperado
├─ diferencia_pct           # porcentaje
└─ estado                   # OK / REVISAR / ERROR_TARIFA
```

### OUTPUT: result dictionary

```python
result = {
    'summary': {
        'total_invoiced': 269.55,      # Suma facturado
        'total_expected': 268.00,      # Suma esperado
        'total_difference_eur': 1.55,  # €
        'total_difference_pct': 0.58,  # %
        'expeditions_count': 40,
        'lines_ok': 36,
        'lines_diff': 4
    },
    'summary_detail': DataFrame([
        {'Concepto': 'Total Facturado', 'Importe': '€269.55'},
        ...
    ]),
    'detail_lines': DataFrame([
        # Todas las 40 líneas
    ]),
    'differences': DataFrame([
        # Solo las 4 con diferencias
    ]),
    'errors': DataFrame([
        # Tarifas no encontradas
    ])
}
```

---

## 🧮 Algoritmo de Cálculo

### Normalización de Peso Tarifable

```python
def calculate_tarifable_weight(row):
    peso_real = row['Peso']
    peso_volumetrico = row['Peso Volumetrico'] if row['Peso Volumetrico'] else 0
    
    # Tomar el máximo
    peso_tarifable = max(peso_real, peso_volumetrico)
    
    return peso_tarifable
```

### Búsqueda de Tarifa

```python
def find_tariff(service, weight, tariff_table):
    # Buscar en tabla donde:
    # - servicio coincida
    # - peso_desde < weight ≤ peso_hasta (TRAMO SUPERIOR)
    
    matching = tariff_table[
        (tariff_table['servicio'] == service) &
        (tariff_table['peso_desde_kg'] < weight) &
        (tariff_table['peso_hasta_kg'] >= weight)
    ]
    
    if len(matching) > 0:
        return matching.iloc[0]['tarifa_base_eur']
    else:
        return None  # TARIFA_NO_LOCALIZADA
```

### Clasificación de Estado

```python
def classify_state(facturado, esperado, diff_eur, diff_pct):
    if esperado is None:
        return 'TARIFA_NO_LOCALIZADA'
    
    if abs(diff_eur) <= 0.02:
        return 'OK_REDONDEO'
    
    if abs(diff_pct) <= 1:
        return 'OK' if abs(diff_eur) < 0.01 else 'REVISAR'
    
    if abs(diff_eur) > 5:
        return 'ERROR_CRITICO'
    
    return 'ERROR_TARIFA'
```

---

## 🔌 Interfaces de Integración

### Cada Nuevo Procesador debe implementar:

```python
class TransportistaPROCESSOR:
    
    def __init__(self, tariff_file, invoice_file, detail_file, 
                 expeditions_file, audit_month):
        pass
    
    def process(self):
        """Retorna result dictionary con estructura estándar"""
        return {
            'summary': {...},
            'detail_lines': DataFrame,
            'differences': DataFrame,
            'errors': DataFrame
        }
```

---

## 📈 Escalabilidad

### Agregar nuevo transportista:

1. **Crear procesador** en `src/processors/xyz_processor.py`
2. **Registrar en config** en `app_config.py`
3. **Actualizar app.py** línea `process_audit()`:
   ```python
   elif carrier == "XYZ":
       processor = XYZProcessor(...)
       return processor.process()
   ```
4. **Probar** con datos reales

---

## 🐛 Estrategia de Validación

```
Nivel 1: INPUT
  ✓ Archivos existen
  ✓ Formato correcto (PDF, XLSX, CSV)
  ✓ Columnas requeridas presentes

Nivel 2: PARSING
  ✓ Lectura de PDF exitosa
  ✓ Desglose extrae sin errores
  ✓ Tarifas cargadas correctamente

Nivel 3: NORMALIZACIÓN
  ✓ Servicios mapeados
  ✓ Pesos calculados
  ✓ Tramos determinados

Nivel 4: MATCHING
  ✓ Tarifas encontradas
  ✓ Cálculos consistentes
  ✓ Cuadre de totales

Nivel 5: OUTPUT
  ✓ Diferencias calculadas
  ✓ Estados clasificados
  ✓ Excel generado
```

---

## 🔐 Requisitos No Funcionales

| Requisito | Especificación |
|-----------|----------------|
| **Rigidez** | No inventa datos. Deja en revisión lo no encontrado |
| **Trazabilidad** | Cada valor tiene origen documentado |
| **Auditabilidad** | Todo exportable a Excel con trazabilidad |
| **Mantenibilidad** | Código modular, configuración centralizada |
| **Performance** | 40 líneas procesadas en <5 segundos |
| **Escalabilidad** | Soportar 7 transportistas sin refactor mayor |
| **Robustez** | Manejo de errores sin fallar completamente |

---

## 📝 Logging

```python
# Estructura de logs
logger.info("Paso 1: Leyendo desglose de factura...")
logger.info(f"Desglose cargado: {len(df)} líneas")
logger.warning("⚠️ Descuadre: €0,15")
logger.error("❌ Error en procesamiento: {str(e)}", exc_info=True)
```

---

**Versión**: 1.0.0 | **Documento**: Arquitectura Técnica | **Fecha**: Mayo 2026
