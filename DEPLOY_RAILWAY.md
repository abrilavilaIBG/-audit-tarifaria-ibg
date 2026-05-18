# 🚀 GUÍA DE DESPLIEGUE EN RAILWAY

## ¿Qué es Railway?

Railway es una plataforma para desplegar aplicaciones en la nube **GRATIS** (hasta ciertos límites).

- ✅ URL pública: `https://tu-app.railway.app`
- ✅ Acceso desde cualquier navegador
- ✅ Sin necesidad de tu PC encendido
- ✅ Almacenamiento temporal de archivos

---

## 🎯 PASOS PARA DESPLEGAR (5 minutos)

### **PASO 1: Preparar carpeta (YA HECHO)**

La carpeta `audit_app` ya contiene:
```
✅ Procfile          (instrucciones para Railway)
✅ runtime.txt       (versión Python)
✅ start.sh          (script de inicio)
✅ requirements.txt  (dependencias)
✅ app.py            (aplicación)
✅ src/              (código)
```

### **PASO 2: Subir a GitHub**

```bash
# 1. Entra a la carpeta
cd audit_app

# 2. Inicializa git
git init
git add .
git commit -m "Auditoría Tarifaria IBG v1.0"

# 3. Crea repositorio en GitHub
# Entra a https://github.com/new
# Nombre: audit-tarifaria-ibg
# Público/Privado: Como prefieras
# NO inicializar con README

# 4. Conecta tu repo local con GitHub
git remote add origin https://github.com/TU_USUARIO/audit-tarifaria-ibg.git
git branch -M main
git push -u origin main
```

### **PASO 3: Desplegar en Railway**

1. **Entra a https://railway.app**
   
2. **Click "Deploy Now"** (arriba a la derecha)

3. **Selecciona "Deploy from GitHub"**

4. **Conecta tu cuenta GitHub**
   - Click "Connect GitHub"
   - Autoriza Railway
   
5. **Selecciona tu repositorio**
   - `audit-tarifaria-ibg`
   - Click "Deploy"

6. **Railway automáticamente:**
   - Clona el código
   - Lee `Procfile`
   - Ejecuta `start.sh`
   - Inicia tu app

7. **Espera 2-3 minutos**
   - Verás logs de compilación
   - Cuando veas ✅ "Running", está listo

8. **Obtén la URL:**
   - En Railway, verás algo como:
     ```
     https://audit-tarifaria-ibg.railway.app
     ```
   - **Esa es tu app online!**

---

## 🌐 ACCEDER A TU APP ONLINE

Una vez desplegada, accede desde:

```
https://audit-tarifaria-ibg.railway.app
```

**Desde cualquier navegador, cualquier dispositivo, sin tu PC encendido.**

---

## 📤 CARGAR ARCHIVOS EN LA APP ONLINE

### **Importante:**
Railway almacena archivos **temporalmente** en memoria.

- ✅ Puedes cargar y procesar facturas
- ✅ Descargar Excel con resultados
- ⚠️ Los archivos desaparecen después de reinicio (no es un problema)

**Para auditorías profesionales:**
- Usa la versión LOCAL si necesitas guardar todo
- O guarda el Excel descargado en tu PC

---

## 🔧 ACTUALIZAR LA APP (si cambias código)

```bash
# 1. Realiza cambios en tu computadora
# 2. Guarda en git
git add .
git commit -m "Descripción del cambio"
git push origin main

# 3. Railway automáticamente redespliega
# En 2-3 minutos, la app se actualiza online
```

---

## 💾 ALTERNATIVA: Usar Base de Datos (Futuro)

Si necesitas guardar histórico de auditorías:

1. Railway ofrece **PostgreSQL gratis** (hasta límites)
2. Podemos agregar persistencia de datos
3. Guardar histórico de todas las auditorías

Déjalo para luego si lo necesitas.

---

## ❌ SOLUCIONAR PROBLEMAS

### **"La app no carga"**
```
→ Revisa logs en Railway dashboard
→ Click en el proyecto → "View Logs"
→ Busca errores
```

### **"Error al subir archivo"**
```
→ Asegúrate que está en formato correcto
→ PDF, XLSX con extensión correcta
→ Máximo 200 MB (configurable)
```

### **"La app es muy lenta"**
```
→ Railway gratis tiene recursos limitados
→ Para producción, sube a plan de pago
→ O usa versión LOCAL para máxima velocidad
```

---

## 📊 COSTOS

### **Plan Gratis (Suficiente para pruebas):**
- ✅ $5/mes de crédito
- ✅ Muy pocas auditorías lo consumen
- ✅ Normalmente GRATIS

### **Plan Profesional:**
- Desde $5/mes
- Más recursos y almacenamiento
- Si crece mucho

---

## 🔒 SEGURIDAD

⚠️ **La app ONLINE es pública** (si no la proteges):

Si quieres **privacidad**:

1. Agrega autenticación con contraseña (podemos hacerlo)
2. O mantén solo LOCAL
3. O despliega en servidor privado

---

## 📋 CHECKLIST DE DESPLIEGUE

```
☐ Carpeta audit_app completa
☐ GitHub cuenta creada
☐ Repositorio subido a GitHub
☐ Railway cuenta creada (railway.app)
☐ Conectado GitHub a Railway
☐ Repositorio seleccionado
☐ Deploy iniciado
☐ Esperó 2-3 minutos
☐ URL pública obtenida
☐ App accesible en navegador
```

---

## ✅ LISTO!

**Tu app auditoría está ONLINE y LISTA PARA USAR.**

Comparte la URL con tu equipo:
```
https://audit-tarifaria-ibg.railway.app
```

Y pueden auditar facturas desde cualquier lugar, cualquier momento.

---

**¿Tienes dudas en el deploy? Preguntame paso a paso.** 🚀

---

Versión: 1.0.0 | Fecha: Mayo 2026 | Railway Deploy Guide
