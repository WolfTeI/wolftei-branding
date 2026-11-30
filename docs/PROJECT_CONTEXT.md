# Memoria del Proyecto — WolfTeI Branding

Este documento preserva el contexto completo, las decisiones de diseño, el estado de cada canal digital y la hoja de ruta del proyecto **WolfTeI Branding** para mantener continuidad entre sesiones y distintas PCs.

---

## 1. Identidad y Decisiones Cerradas

* **Marca:** `WolfTeI` (respetar `W`, `T` e `I` en mayúsculas).
* **Fundador & Tech Lead:** Carlos Alberto Prost (único integrante actual; tono técnico serio, arquitectura sólida, seguridad desde el diseño).
* **Eslogan oficial:** `"Transformando ideas en soluciones digitales."`
* **Variante corta:** `"Soluciones digitales"`
* **Canales y datos oficiales vigentes:**
  * Web: `https://wolftei.com.ar`
  * Email: `info@wolftei.com.ar`
  * Teléfono / WhatsApp: `+54 9 11 7812-8754` (`https://wa.me/5491178128754`)
  * Ubicación: `Buenos Aires, Argentina`
  * GitHub: `https://github.com/WolfTeI`
  * LinkedIn: `https://www.linkedin.com/company/wolftei/`
  * Instagram: `https://www.instagram.com/wolftei.software/`
  * Facebook: `https://facebook.com/wolftei.software/` (antes `profile.php?id=61593630560412`)

### Reglas Visuales Acordadas
1. **Isotipo (`wolftei-isotipo-master.webp`, `2800×2800` RGBA transparente):**
   * **Prohibido apoyarlo sobre fondos blancos o muy claros:** las orejas y puntas blancas del lobo sobresalen fuera del círculo azul (`#1F2685`) y se pierden sobre blanco.
   * **Avatares de perfil y Firma de correo:** Usar degradado **Azul Marino Profundo (`#0C184A` → `#183082`)** con halo sutil cian (`#23A8E4`) detrás del círculo.
   * **Banners grandes, portadas, wallpapers y placas de redes:** Usar **fondo negro profundo (`#03050C` / `#020308`)** con resplandores azul/cian.
2. **Wordmark oficial:** Bicolor `Wolf` (`#FFFFFF`) + `TeI` (`#23A8E4`).
3. **Tipografías oficiales (`brand/fonts/`):**
   * Display / Títulos: `Exo 2 Bold`
   * Cuerpo / Eslogan: `Plus Jakarta Sans` (`Regular` / `SemiBold`)
   * Fallback web (`wolftei.com.ar`): `Roboto`
   * Fallback firma HTML: `Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif`
4. **Layouts oficiales:**
   * **Layout 1 (Horizontal):** Banners OG/Hero y portadas de redes (logo a la izquierda + wordmark bicolor + eslogan + línea sutil cian + URL).
   * **Layout 3 (Hero Centrado):** Wallpapers 2K y placa cuadrada de presentación.
5. **Fuente única de verdad:** Todo color, tipografía, texto, formato y servicio vive en `brand/brand-tokens.json` y se regenera con `python scripts/brand_generator.py`.

---

## 2. Estado de Canales y Entregables Completados

### Firma de Correo (`email-signature/`)
* **Decisión de diseño:** Opción 2 (**corte chevron dinámico** azul marino `#0C184A` → `#183082` con borde cian `#23A8E4`), **sin fila de redes sociales**.
* **Motivo de versión PNG:** El cliente de correo del usuario restringe pegar HTML crudo por seguridad, por lo que se generaron:
  * `email-signature/wolftei-signature-carlos.png` (`540×176 px`, tamaño real listo para insertar).
  * `email-signature/wolftei-signature-carlos-2x.png` (`1080×352 px`, Retina).
* También se mantienen `signature.html`, `preview.html`, `preview.css`, `preview.js` y `assets/logos/wolftei-signature-badge.png` (`304×352` RGBA).

### GitHub (`WolfTeI` & `wolftei-branding`)
* Perfil `https://github.com/WolfTeI` configurado con avatar `social/wolftei-avatar-navy-1024.png`, bio, empresa `WolfTeI`, ubicación, web y 4 redes sociales.
* Social preview de `wolftei-branding` configurado con `social/covers/github-social-preview.png` (`1280×640`).
* Repositorio especial `WolfTeI/WolfTeI` clonado localmente en `/WolfTeI/` (ignorado en `.gitignore` de `wolftei-branding`, con `carlosprost` agregado como colaborador) y actualizado con banner oficial, servicios y contacto.

### LinkedIn
* Página de empresa (`linkedin.com/company/wolftei/`) actualizada con avatar navy + `social/covers/linkedin-company-cover.png` (`1128×191`), lema, descripción y especialidades.
* Perfil personal de Carlos actualizado con `social/covers/linkedin-personal-cover.png` (`1584×396`, con margen izquierdo libre para la foto de perfil).
* Primer post de presentación publicado con `social/posts/wolftei-presentacion-1080x1080.png` y reposteado desde el perfil personal.

### Facebook (`facebook.com/wolftei.software/`)
* URL limpia configurada (`wolftei.software`), avatar navy + `social/covers/facebook-cover.png` (`1640×624`), presentación corta (99 caracteres) y botón de llamada a la acción configurado.

### Instagram (`@wolftei.software`)
* Foto de perfil navy actualizada, nombre `WolfTeI` y presentación optimizada (`143/150` caracteres).
* *(Nota técnica: Instagram Web restringe editar Nombre y Enlaces secundarios; para agregar enlace adicional de WhatsApp se usa la app móvil o Centro de Cuentas).*

### Etapa 2 — Kit de Marketing y Automatización
* **6 placas de servicios (`1080×1080`):** `social/posts/service-*.png` (Desarrollo Web, WebApps a Medida, Escritorio, Android, Ciberseguridad, Calipso ERP).
* **5 portadas de Historias Destacadas (`1080×1920`):** `social/highlights/highlight-*.png` (Servicios, Seguridad, Calipso ERP, Proyectos, Contacto).
* **Flyer comercial `4:5` (`1080×1350`):** `social/flyers/wolftei-flyer-servicios-4x5.png` con resúmenes cortos dedicados (sin truncamiento) y CTA directo.
* **CLI de generación:** `python scripts/brand_generator.py --post "..." --subtitle "..." --tag "..." --bullets "..." --icon ...`.

---

## 3. Próximos Pasos Sugeridos (Backlog)

* Actualizar en `wolftei.com.ar` la imagen `og:image` (`assets/banners/wolftei-banner-og.webp` en lugar del banner viejo con marca de agua).
* Publicar progresivamente las 6 placas de servicios y subir las 5 portadas de Historias Destacadas en `@wolftei.software`.
* Crear plantillas corporativas adicionales si se necesitan (presupuestos PDF/HTML, carruseles técnicos LinkedIn/Instagram, vectorización SVG del isotipo).

---

<!-- AUTO-CONTEXT:START -->
## Estado Sincronizado del Repositorio

- **Marca / Eslogan:** `WolfTeI` — *"Transformando ideas en soluciones digitales."*
- **Outputs configurados:** 10 principales · 6 placas de servicio · 5 highlights
- **Archivos inventariados:** 54 en 8 áreas

### Resumen por carpeta
- **`(root)`**: 4 archivo(s)
  - `.gitignore`
  - `AGENTS.md`
  - `README.md`
  - `SECURITY_REPORT.md`
- **`assets`**: 13 archivo(s)
  - `assets/banners/wolftei-banner-dark.webp`
  - `assets/banners/wolftei-banner-hero-1080p.webp`
  - `assets/banners/wolftei-banner-legacy.png`
  - `assets/banners/wolftei-banner-og.webp`
  - `assets/banners/wolftei-banner-web.webp`
  - `assets/logos/favicon.ico`
  - `assets/logos/wolftei-isotipo-512.png`
  - `assets/logos/wolftei-isotipo-master.webp`
  - `assets/logos/wolftei-isotipo-signature.png`
  - `assets/logos/wolftei-signature-badge.png`
  - `assets/motion/wolftei-banner-reveal.mp4`
  - `assets/wallpapers/wolftei-wallpaper-2k-clean.jpg`
  - `assets/wallpapers/wolftei-wallpaper-2k.jpeg`
- **`brand`**: 5 archivo(s)
  - `brand/BRAND_GUIDELINES.md`
  - `brand/brand-tokens.json`
  - `brand/fonts/Exo2-Bold.ttf`
  - `brand/fonts/PlusJakartaSans-Regular.ttf`
  - `brand/fonts/PlusJakartaSans-SemiBold.ttf`
- **`docs`**: 1 archivo(s)
  - `docs/PROJECT_CONTEXT.md`
- **`email-signature`**: 7 archivo(s)
  - `email-signature/README.md`
  - `email-signature/preview.css`
  - `email-signature/preview.html`
  - `email-signature/preview.js`
  - `email-signature/signature.html`
  - `email-signature/wolftei-signature-carlos-2x.png`
  - `email-signature/wolftei-signature-carlos.png`
- **`scripts`**: 3 archivo(s)
  - `scripts/brand_generator.py`
  - `scripts/marketing_renderer.py`
  - `scripts/update_context.py`
- **`social`**: 20 archivo(s)
  - `social/covers/facebook-cover.png`
  - `social/covers/github-social-preview.png`
  - `social/covers/linkedin-company-cover.png`
  - `social/covers/linkedin-personal-cover.png`
  - `social/flyers/wolftei-flyer-servicios-4x5.png`
  - `social/highlights/highlight-contacto.png`
  - `social/highlights/highlight-erp.png`
  - `social/highlights/highlight-proyectos.png`
  - `social/highlights/highlight-seguridad.png`
  - `social/highlights/highlight-servicios.png`
  - `social/posts/service-android.png`
  - `social/posts/service-calipso-erp.png`
  - `social/posts/service-ciberseguridad.png`
  - `social/posts/service-desarrollo-web.png`
  - `social/posts/service-escritorio.png`
  - `social/posts/service-webapps.png`
  - `social/posts/wolftei-presentacion-1080x1080.png`
  - `social/wolftei-avatar-dark-1024.png`
  - `social/wolftei-avatar-dark-256.png`
  - `social/wolftei-avatar-navy-1024.png`
- **`tests`**: 1 archivo(s)
  - `tests/test_branding.py`

### Últimos commits
- `af0ed05` (2026-11-30): feat(context): add auto-updating AGENTS.md, project memory, git hook and CI sync
- `cc64993` (2026-11-30): feat(marketing): add service posts, highlight covers, WhatsApp flyer and CLI renderer
- `1219619` (2026-11-30): chore: ignore nested WolfTeI profile repository
- `61506c2` (2026-11-30): feat(brand): add design tokens, official fonts, automated generator and social kit
- `c409d1e` (2026-11-30): feat(signature): add ready-to-upload 1x and 2x PNG signature images
- `22f69d8` (2026-11-30): feat(signature): implement navy chevron badge design without social links
- `f3ab442` (2026-11-30): fix(signature): use dark midnight background behind logo and document contrast rule
- `a3c1dde` (2026-11-30): feat: initialize WolfTeI branding repository and corporate email signature
<!-- AUTO-CONTEXT:END -->
