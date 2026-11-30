# Guía de Identidad Visual — WolfTeI

> **Versión:** 1.1.0  
> **Eslogan oficial:** *"Transformando ideas en soluciones digitales."*  
> **Variante corta:** *"Soluciones digitales"*  
> **Fuente única de verdad (Tokens):** `brand/brand-tokens.json` (generación automática vía `python scripts/brand_generator.py`)

---

## 1. Posicionamiento y Mensajes Clave

* **Nombre de marca:** `WolfTeI` *(respetar `W` y `T` mayúsculas, `I` final mayúscula según la identidad de `wolftei.com.ar`)*.
* **Eslogan principal:** `Transformando ideas en soluciones digitales.`
  * *Uso:* Web institucional, firmas de correo, presentaciones, portadas de redes y presupuestos.
* **Eslogan corto / Tagline:** `Soluciones digitales`
  * *Uso:* Espacios reducidos, badges, cabeceras compactas y descripciones de perfil.
* **Áreas de servicio:** Desarrollo Web, Sistemas & WebApps a Medida, Software de Escritorio, Apps Móviles Android, Desarrollo Backend, Ciberseguridad e Integración Calipso ERP.
* **Nota de unificación:** El archivo histórico `assets/banners/wolftei-banner-legacy.png` conserva el eslogan anterior (*"Comunicación sin Límites - Tu Conexión al Futuro"*) únicamente como referencia de archivo. Toda pieza nueva debe utilizar el eslogan oficial vigente.

---

## 2. Logotipo e Isotipo

| Archivo | Uso recomendado | Fondo | Dimensiones |
| :--- | :--- | :--- | :--- |
| `assets/logos/wolftei-isotipo-master.webp` | Archivo maestro para diseño e impresión | Transparente | 2800 × 2800 px |
| `assets/logos/wolftei-isotipo-512.png` | Web, documentos, presentaciones y apps | Transparente | 512 × 512 px |
| `assets/logos/wolftei-isotipo-signature.png` | Isotipo base transparente para composiciones | Transparente | 192 × 192 px |
| `assets/logos/wolftei-signature-badge.png` | Panel chevron azul marino para firma de correo | Azul marino `#0C184A`→`#183082` + corte transparente | 304 × 352 px |
| `assets/logos/favicon.ico` | Ícono de navegador para sitios web | Multi-resolución | `.ico` |
| `social/wolftei-avatar-navy-1024.png` | Avatar oficial de perfil (GitHub, LinkedIn, Instagram, WhatsApp) | Azul marino `#0C184A`→`#183082` + halo `#23A8E4` | 1024 × 1024 px |
| `social/wolftei-avatar-dark-1024.png` | Variante alternativa con fondo oscuro `#060913` | Oscuro `#060913` | 1024 × 1024 px |
| `social/wolftei-avatar-dark-256.png` | Avatar histórico optimizado para miniaturas | Oscuro `#030303` | 256 × 256 px |

### Reglas de uso del logo y superficies
1. **Nunca apoyar el isotipo sobre fondos blancos o muy claros:** El lobo blanco sobresale intencionalmente fuera del círculo azul (`#1F2685`), por lo que sobre fondo blanco las puntas y orejas se pierden.
2. **Avatares de perfil y firma de correo:** Apoyar siempre sobre **azul marino profundo (`#0C184A` → `#183082`)** con halo sutil cian (`#23A8E4`) detrás del círculo.
3. **Banners grandes, portadas de redes, placas y wallpapers:** Apoyar siempre sobre **fondo negro profundo (`#03050C` / `#020308`)** con resplandor azul/cian.
4. **Wordmark oficial bicolor:** Escribir `Wolf` en `#FFFFFF` y `TeI` en `#23A8E4` con la tipografía `Exo 2 Bold`.
5. No deformar proporciones, no cambiar el azul del círculo del isotipo ni recortar los trazos que sobresalen del perímetro circular.

---

## 3. Paleta de Colores Oficial

Colores medidos directamente sobre el isotipo maestro, el banner y la web oficial (`wolftei.com.ar`):

| Rol | Nombre | HEX | RGB | Uso |
| :--- | :--- | :--- | :--- | :--- |
| **Primario Marca** | Azul WolfTeI | `#1F2685` | `31, 38, 133` | Círculo del isotipo, encabezados de firma, acentos institucionales |
| **Fondo Institucional** | Azul Marino Profundo | `#0C184A` → `#183082` | `12, 24, 74` | Panel chevron de firma de correo, tarjetas y fondos corporativos |
| **Acento Tech** | Cian Circuito | `#23A8E4` | `35, 168, 228` | Detalles tecnológicos, divisores, filete diagonal y halos |
| **Primario UI Web** | Índigo WolfTeI | `#3F51B5` | `63, 81, 181` | Botones, componentes UI en `wolftei.com.ar` |
| **Secundario UI** | Azul Digital | `#1976D2` | `25, 118, 210` | Enlaces en fondo claro, estados activos e íconos |
| **Neutro Claro** | Blanco Puro | `#FFFFFF` | `255, 255, 255` | Lobo del isotipo, fondos limpios, texto sobre oscuro |
| **Neutro Oscuro** | Midnight Wolf | `#060913` | `6, 9, 19` | Fondos de avatar, wallpapers y headers oscuros |
| **Texto Principal** | Grafito | `#1E293B` | `30, 41, 59` | Cuerpo de texto sobre fondos claros |
| **Texto Secundario** | Pizarra | `#64748B` | `100, 116, 139` | Cargos, metadatos y eslogan secundario |

---

## 4. Tipografía Oficial

* **Wordmark y Títulos de Marca (Banners, Portadas, Placas):** `Exo 2` (`700 Bold`) — almacenada en `brand/fonts/Exo2-Bold.ttf`.
* **Eslogan, Subtítulos y Cuerpo de Marketing:** `Plus Jakarta Sans` (`400 Regular` / `600 SemiBold`) — almacenada en `brand/fonts/PlusJakartaSans-*.ttf`.
* **Web (`wolftei.com.ar`):** `Roboto` (`300`, `400`, `500`), con fallback del sistema (`system-ui, -apple-system, "Segoe UI", Arial, sans-serif`).
* **Firmas de correo HTML:** Pila segura multi-cliente `Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif`.

---

## 5. Canales Oficiales

* **Web:** https://wolftei.com.ar
* **Email:** info@wolftei.com.ar
* **Teléfono / WhatsApp:** +54 9 11 7812-8754
* **Ubicación:** Buenos Aires, Argentina
* **GitHub:** https://github.com/WolfTeI
* **LinkedIn:** https://www.linkedin.com/company/wolftei/
* **Instagram:** https://www.instagram.com/wolftei.software/
* **Facebook:** https://www.facebook.com/profile.php?id=61593630560412
