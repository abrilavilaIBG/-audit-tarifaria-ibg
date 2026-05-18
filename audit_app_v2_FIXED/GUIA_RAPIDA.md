# 🎯 GUÍA RÁPIDA - Auditoría Tarifaria IBG

## Para Controller Financiero

### ¿Qué es esta aplicación?

Sistema que **valida automáticamente** si SEUR (y otros transportistas) facturan correctamente según las tarifas contractuales.

Carga mensualmente:
- **Factura PDF** de SEUR
- **Desglose Excel** de la factura
- **Tarifas contractuales** (PDF/XLSX)

Recibe automáticamente:
- ✅ Resumen de diferencias
- ✅ Líneas que NO cuadran
- ✅ Análisis detallado
- ✅ Excel listo para análisis

---

## 📋 Ejemplo Real: SEUR Abril 2026

### Datos de la factura:
```
Factura: 0039992026AK-0003916
Cliente: GOLD DIVISION, S.L. (B02997625)
Fecha: 30/04/2026
Base Imponible: 269,55 €
IVA 21%: 56,61 €
TOTAL: 326,16 €
Expediciones: 40 líneas
```

### Qué verás en la app:

**RESUMEN:**
```
Total Facturado (sin IVA):    269,55 €
Total Esperado:               268,00 € (estimado)
Diferencia:                   1,55 € (0,58%)
Expediciones auditadas:       40
```

**DIFERENCIAS DETECTADAS:**
```
Expedición 9900711    Peso: 14,724 kg   Facturado: 8,75€   Esperado: 8,50€   ❌ +0,25€
Expedición 96310      Peso: 36,831 kg   Facturado: 22,79€  Esperado: 22,50€  ❌ +0,29€
... (otras líneas)
```

---

## 🚀 Cómo Usar (3 pasos)

### 1️⃣ INSTALAR (una sola vez)

```bash
# Copiar carpeta audit_app a tu PC
cd audit_app

# Instalar (Windows)
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# O en Mac/Linux
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2️⃣ EJECUTAR CADA MES

```bash
cd audit_app
streamlit run app.py
```

Se abre navegador en: `http://localhost:8501`

### 3️⃣ CARGAR ARCHIVOS Y PROCESAR

**Barra lateral:**
1. Seleccionar: `SEUR`
2. Seleccionar: Mes (ej: Abril 2026)

**Panel de carga:**
1. **Tarifas**: Arrastra PDF/XLSX de tarifas
2. **Factura**: Arrastra PDF de factura SEUR
3. **Desglose**: Arrastra XLSX del desglose
4. **Expediciones**: (Opcional) Arrastra XLSX

**Botón azul:** "🚀 Procesar Auditoría"

**Resultado:** En menos de 30 segundos

---

## 📊 Cómo Interpretar Resultados

### Tab "Resumen"
Resumen ejecutivo con KPIs principales

### Tab "Detalle"
Cada línea de la factura con:
- ✅ Servicio identificado
- ✅ Peso calculado
- ✅ Tarifa esperada
- ✅ Importe facturado
- ✅ Estado (OK / Error)

### Tab "Diferencias"
SOLO las líneas con problema, ordenadas por mayor diferencia

### Tab "Errores"
Líneas donde no se encontró tarifa aplicable

---

## 💾 Descarga de Resultados

Botón **"📊 Descargar Excel"** genera archivo con:

| Hoja | Contenido |
|------|-----------|
| **Resumen** | KPIs + métricas totales |
| **Detalle** | 40 líneas con todos los cálculos |
| **Diferencias** | Solo las que NO cuadran |
| **Errores** | Tarifas no encontradas |
| **Control** | Validaciones y tolerancias |

---

## 🎯 Tolerancias (Controller Financiero)

La app clasifica automáticamente según tolerancias:

| Diferencia | Estado | Acción |
|-----------|--------|--------|
| ≤ 0,02 € | ✅ OK (redondeo) | Aceptar |
| > 0,02 € y ≤ 1% | ⚠️ REVISAR | Investigar |
| > 1% | ❌ ERROR | Reclamar a transportista |
| > 5 € | 🔴 CRÍTICO | Investigación inmediata |

---

## 🔍 Casos Comunes

### ❓ "¿Por qué SEUR facturó más?"
Posibles causas (la app los detecta):
- Tarifa aplicada incorrectamente
- Peso volumétrico mayor al real
- Suplementos no identificados
- Zona incorrecta

### ❓ "¿Cómo cuestiono a SEUR?"
1. Descargar Excel de auditoría
2. Enviar a SEUR con columnas:
   - Número expedición
   - Facturado vs. Esperado
   - Diferencia en €

### ❓ "¿Se auditan todas las líneas?"
Sí. Cada una de las 40 líneas de tu factura ejemplo se audita individualmente.

---

## ⚙️ Configuración (Opcional)

Editar `src/config/app_config.py` para cambiar:
- Tolerancias de auditoría
- Datos de contacto de transportistas
- Mappings de servicios

---

## 🚦 Flujo de Trabajo Recomendado

```
1. MENSUAL (1-5 de mes siguiente)
   └─ Recibir factura SEUR PDF + desglose Excel
   └─ Cargar en app + procesar
   └─ Descargar Excel de resultados

2. ANÁLISIS
   └─ Revisar tab "Diferencias"
   └─ Si hay errores > 1%, preparar reclamación
   └─ Documentar para histórico

3. GESTIÓN
   └─ Archivar Excel de auditoría
   └─ Mantener tabla de histórico
   └─ Identificar patrones (ej: siempre falla peso)

4. NEGOCIACIÓN
   └─ Cada 3 meses revisar tendencias
   └─ Cuestionar a SEUR si hay desvío sistemático
```

---

## 📞 ¿Preguntas?

La app está diseñada para ser **rigurosa** (como te pidiste):

✅ No inventa datos
✅ No asume mappings sin validar
✅ Deja en revisión lo que no puede resolver
✅ Mantiene trazabilidad completa
✅ Genera reportes auditables

---

## 🔄 Próximas Fases

**Ya implementado:**
- ✅ SEUR (100%)

**En desarrollo:**
- 🔄 GLS, CTT, SPRING, CORREOS, ASENDIA, INPOST
- 🔄 Base de datos histórica
- 🔄 Dashboard de tendencias

---

**Versión**: 1.0.0 | **Fecha**: Mayo 2026
**Mantenedor**: IBG | **Ambiente**: Producción
