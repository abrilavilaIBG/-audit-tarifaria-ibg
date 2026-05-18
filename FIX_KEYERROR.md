# 🔧 INSTRUCCIONES PARA ACTUALIZAR TU APP EN RAILWAY

El error ya está **CORREGIDO**.

---

## 📥 OPCIÓN 1: Actualizar desde tu PC (MÁS FÁCIL)

### **Paso 1: Descargar el ZIP corregido**

Descarga: `audit_app_v2_FIXED.zip`

### **Paso 2: Extraer y reemplazar**

1. Extrae el ZIP en tu PC
2. Copia los archivos corregidos:
   - `app.py` (en la raíz)
   - `src/processors/seur_processor.py`

3. Pégalos en tu carpeta local `audit_app_v2/` (reemplazando)

### **Paso 3: Subir a GitHub**

```bash
cd audit_app_v2

# Verifica que los archivos están corregidos
git status

# Guarda los cambios
git add app.py src/processors/seur_processor.py
git commit -m "Corregir KeyError en diferencias - agregar diferencia_abs"
git push origin main
```

### **Paso 4: Railway redespliega automáticamente**

- Espera 2-3 minutos
- Railway verá los cambios en GitHub
- Redesplegará automáticamente
- ¡Recarga tu app en navegador!

---

## 📝 LO QUE CORREGÍ:

### **En `app.py` (línea 280-290):**
```python
# ANTES (ERROR):
differences_df = differences_df.sort_values('diferencia_abs', ascending=False)

# AHORA (CORREGIDO):
if 'diferencia_abs' not in differences_df.columns and 'diferencia_eur' in differences_df.columns:
    differences_df['diferencia_abs'] = differences_df['diferencia_eur'].abs()

if 'diferencia_abs' in differences_df.columns:
    differences_df = differences_df.sort_values('diferencia_abs', ascending=False)
```

### **En `src/processors/seur_processor.py`:**
```python
# Agregué creación de columna diferencia_abs antes de devolverla
differences['diferencia_abs'] = differences['diferencia_eur'].abs()
```

---

## ✅ VERIFICACIÓN:

Después de hacer `git push`:

1. Abre Railway dashboard
2. Verifica que el deployment esté **ACTIVE**
3. Abre tu app: `https://audit-tarifaria-ibg-...railway.app`
4. Carga una factura SEUR de prueba
5. ¡El error debería estar corregido! ✅

---

## 🚀 PRÓXIMOS PASOS:

Una vez que funcione:
1. Prueba con tu factura SEUR real
2. Descarga el Excel de resultados
3. Valida que todo funciona correctamente

---

## 📞 SI TIENES PROBLEMAS:

1. Verifica que `git push` se completó
2. Espera 2-3 minutos para que Railway redeploy
3. Recarga la app en navegador (Ctrl+F5)
4. Si aún falla, manda un screenshot del error

---

**¡Esto debería resolver el problema!** 🎉

Versión: 1.0.1 (Bugfix)
Fecha: 18 de mayo de 2026
