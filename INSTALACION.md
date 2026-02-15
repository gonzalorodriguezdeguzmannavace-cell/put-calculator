# 📱 GUÍA DE INSTALACIÓN - PUT Calculator PWA

## Opción 1: Instalación Directa en tu Pixel 9 (RECOMENDADA) 🚀

### Paso 1: Sube los archivos a un hosting gratuito

Necesitas alojar la PWA en internet. Te recomiendo **Netlify** (gratis y muy fácil):

1. Ve a https://app.netlify.com/drop
2. Arrastra la carpeta completa `pwa_put_calculator` a la ventana
3. ¡Listo! Te darán una URL como: `https://tu-calculadora.netlify.app`

### Paso 2: Instala la App en tu Pixel 9

1. **Abre Chrome** en tu Pixel 9
2. **Ve a la URL** que te dio Netlify
3. Verás un banner en la parte superior que dice **"Instalar como App"** o **"Agregar a pantalla de inicio"**
4. Toca **"Instalar"**
5. ¡La app se instalará como si fuera de Google Play! 🎉

### Paso 3: Úsala como App Nativa

- Aparecerá un icono morado con "PUT $" en tu pantalla de inicio
- Funciona **100% offline** (después de la primera carga)
- Guarda automáticamente tus últimos datos ingresados
- Se ve y funciona como una app nativa

---

## Opción 2: Instalación Manual (Sin hosting web) 📁

Si prefieres NO usar hosting online:

1. **Descarga la carpeta** `pwa_put_calculator` completa en tu Pixel 9
2. **Instala una app** de servidor HTTP local, como:
   - "Simple HTTP Server" (Google Play)
   - "Web Server for Chrome"
3. **Apunta el servidor** a la carpeta descargada
4. **Abre en Chrome** la dirección local (ej: http://localhost:8080)
5. **Instala desde Chrome** usando el menú ⋮ → "Instalar aplicación"

---

## Opción 3: Uso Directo sin Instalación 💻

Simplemente abre el archivo `index.html` con Chrome en tu Pixel 9:

1. Descarga la carpeta
2. Abre el archivo `index.html` con Chrome
3. Ya puedes usarla (pero no aparecerá como app en tu pantalla de inicio)

---

## ✨ Características de la PWA

✅ **Funciona offline** - Una vez cargada, funciona sin internet
✅ **Guarda tus datos** - Recuerda tus últimas operaciones
✅ **Diseño móvil** - Optimizada para pantallas de smartphone
✅ **Icono personalizado** - Icono morado profesional con "PUT $"
✅ **Instalable** - Se instala como app nativa
✅ **Rápida** - Carga instantánea después de la instalación
✅ **Segura** - Todos los cálculos se hacen en tu dispositivo

---

## 🎯 Recomendación Final

**Para la mejor experiencia, usa la Opción 1 con Netlify:**
- Es gratis
- Toma 2 minutos
- Siempre tendrás la última versión
- Puedes compartir el link con quien quieras
- Se instala profesionalmente como una app de verdad

---

## 📞 Soporte

Si tienes problemas con la instalación, estos son los pasos más comunes:

**Problema: No aparece el banner de instalación**
- Solución: Abre el menú de Chrome (⋮) y busca "Instalar aplicación" o "Agregar a pantalla de inicio"

**Problema: Los iconos no se ven**
- Solución: Asegúrate de subir TODOS los archivos de la carpeta, incluyendo los .png

**Problema: No funciona offline**
- Solución: Después de abrir la app por primera vez, ciérrala y vuelve a abrirla. Ahí se activará el modo offline.
