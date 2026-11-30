# WolfTeI Branding

Repositorio centralizado de identidad visual, activos gráficos, lineamientos de marca y plantillas corporativas de **WolfTeI**.

> **"Transformando ideas en soluciones digitales."**

---

## Estructura del repositorio

```text
wolftei-branding/
├── assets/
│   ├── logos/              # Isotipo master transparente (.webp), variantes .png y favicon.ico
│   ├── banners/            # Banner oficial OG (1200×630), Hero (1080p) y referencias previas
│   ├── wallpapers/         # Fondos de pantalla corporativos (2K)
│   └── motion/             # Video animado del banner institucional (.mp4)
├── brand/
│   ├── fonts/              # Tipografías oficiales (Exo 2 & Plus Jakarta Sans)
│   ├── brand-tokens.json   # Fuente única de verdad (colores, fuentes, formatos, copy)
│   └── BRAND_GUIDELINES.md # Manual de identidad visual y reglas de uso
├── email-signature/
│   ├── wolftei-signature-carlos.png    # Firma lista como imagen (540×176 px)
│   ├── wolftei-signature-carlos-2x.png # Versión Retina 2x (1080×352 px)
│   ├── signature.html      # Firma HTML lista para clientes con soporte HTML
│   ├── preview.html        # Vista previa interactiva con botón de copiado rápido
│   ├── preview.css         # Estilos de la página de vista previa
│   ├── preview.js          # Lógica de copiado enriquecido (HTML + texto plano)
│   └── README.md           # Guía paso a paso para configurar la firma
├── scripts/
│   └── brand_generator.py  # Generador automático desde brand-tokens.json
├── social/
│   ├── covers/             # Portadas de LinkedIn, Facebook y GitHub Social Preview
│   ├── posts/              # Placas listas para redes sociales
│   └── wolftei-avatar-navy-1024.png # Avatar oficial en azul marino + halo cian
├── tests/                  # Suite de validación automática de assets, firma y seguridad
├── SECURITY_REPORT.md      # Reporte de seguridad de activos estáticos y HTML
└── README.md
```

---

## Recursos principales

* **Manual de marca:** [brand/BRAND_GUIDELINES.md](brand/BRAND_GUIDELINES.md)
* **Isotipo transparente (Master 2800×2800):** `assets/logos/wolftei-isotipo-master.webp`
* **Isotipo transparente (512×512 PNG):** `assets/logos/wolftei-isotipo-512.png`
* **Firma de correo corporativa:** [email-signature/README.md](email-signature/README.md)
* **Avatares para redes sociales:** `social/wolftei-avatar-dark-1024.png`

---

## Validación y regeneración automática

Para regenerar todos los banners, portadas y avatares a partir de `brand/brand-tokens.json`:

```bash
python scripts/brand_generator.py
```

Para verificar que todos los activos, tokens, enlaces, colores y la firma cumplen con los estándares del repositorio:

```bash
python -m unittest discover -s tests -v
```
