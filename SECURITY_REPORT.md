# Security Report — WolfTeI Branding

> **Estándares de referencia:** ISO/IEC 27001, ISO/IEC 27034 y OWASP Top 10.  
> **Alcance:** Repositorio de activos visuales estáticos, guía de marca, plantillas HTML de firma de correo y scripts de validación local.

---

## 1. Superficie de ataque y vectores analizados

Al tratarse de un repositorio de identidad visual sin backend ni base de datos, los vectores de exposición se concentran en:

1. **Plantillas HTML de firma de correo (`email-signature/`):**
   * Riesgo de ejecución de scripts o contenido activo bloqueado/marcado como phishing por clientes de correo.
   * Riesgo de enlaces externos manipulados o hacia orígenes no cifrados (`http://`).
   * Riesgo en la vista previa interactiva (`email-signature/preview.html`) frente a inyección DOM o carga de recursos de terceros no confiables.
2. **Activos binarios e imágenes (`assets/`, `social/`):**
   * Exposición accidental de metadatos sensibles (EXIF/rutas locales) o contenido no verificado.
3. **Repositorio público (`WolfTeI/wolftei-branding`):**
   * Exposición involuntaria de credenciales, tokens, rutas absolutas del sistema operativo o correos personales privados.

---

## 2. Política de mitigación implementada

* **HTML seguro para clientes de correo (`signature.html`):**
  * Sin etiquetas `<script>`, `<iframe>`, `<object>`, ni manejadores de eventos inline (`onclick`, `onload`, etc.).
  * Todos los enlaces y fuentes de imagen utilizan estrictamente `https://`, `mailto:` o `tel:` sobre dominios oficiales de WolfTeI y GitHub (`wolftei.com.ar`, `raw.githubusercontent.com/WolfTeI/...`, `wa.me`, `linkedin.com`, `instagram.com`, `facebook.com`, `github.com`).
  * Atributos `rel="noopener noreferrer"` y `target="_blank"` en enlaces externos de la vista previa.
* **Vista previa desacoplada (`preview.html` + `preview.css` + `preview.js`):**
  * Separación estricta de HTML, CSS y JS sin código ejecutable inline en el documento HTML.
  * Uso de `textContent` y `navigator.clipboard` sin `eval()` ni `innerHTML` sobre entradas dinámicas.
* **Automatización de contexto (`AGENTS.md`, `scripts/update_context.py`, `.githooks/pre-commit`, `.github/workflows/sync-context.yml`):**
  * Solo procesa metadatos públicos del repositorio (`brand-tokens.json`, listado de archivos y mensajes de commit) con la biblioteca estándar de Python.
  * El workflow de GitHub Actions solicita únicamente el permiso mínimo necesario (`contents: write`) sobre `GITHUB_TOKEN`, sin secretos adicionales ni ejecución de scripts externos no fijados.
* **Cero hardcodeo de secretos y rutas locales:**
  * `.gitignore` bloquea archivos `.env` y temporales.
  * La suite automatizada `tests/test_branding.py` verifica que no existan rutas locales absolutas (`C:\Users\...`) ni patrones de credenciales dentro de los archivos versionados.

---

## 3. Criptografía y almacenamiento

* Este repositorio **no almacena secretos, contraseñas, tokens ni datos personales sensibles**.
* El transporte de activos referenciados por la firma se realiza exclusivamente sobre TLS (`https://`).
* No se utilizan algoritmos criptográficos deprecados (MD5, SHA-1) ni almacenamiento persistente de credenciales.

---

## 4. Auditoría de dependencias y verificación continua

* **Dependencias externas en runtime:** Ninguna en los entregables HTML/CSS/JS de firma (0 librerías de terceros en CDN, evitando ataques de cadena de suministro en clientes de correo).
* **Validación local:** Se ejecuta `python -m unittest discover -s tests -v` (solo biblioteca estándar de Python y Pillow en desarrollo local si se regeneran assets) para validar:
  * Integridad de archivos gráficos y transparencia del isotipo.
  * Ausencia de `<script>` en `email-signature/signature.html`.
  * Enlaces HTTPS válidos y presencia de datos corporativos vigentes.
  * Ausencia de rutas locales absolutas o secretos en todo el repositorio.
