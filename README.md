# WolfTeI Branding

Repositorio centralizado de identidad visual, activos gráficos, lineamientos de marca y plantillas corporativas de **WolfTeI**.

> **"Transformando ideas en soluciones digitales."**

---

## Estructura del repositorio

```text
wolftei-branding/
├── .github/workflows/
│   └── sync-context.yml      # Sincronización automática de contexto y CI en cada push
├── .githooks/
│   └── pre-commit            # Actualiza AGENTS.md y docs/PROJECT_CONTEXT.md al commitear
├── assets/
│   ├── logos/              # Isotipo master transparente (.webp), variantes .png y favicon.ico
│   ├── banners/            # Banner oficial OG (1200×630), Hero (1080p) y referencias previas
│   ├── wallpapers/         # Fondos de pantalla corporativos (2K)
│   └── motion/             # Video animado del banner institucional (.mp4)
├── brand/
│   ├── fonts/              # Tipografías oficiales (Exo 2 & Plus Jakarta Sans)
│   ├── brand-tokens.json   # Fuente única de verdad (colores, fuentes, formatos, copy)
│   └── BRAND_GUIDELINES.md # Manual de identidad visual y reglas de uso
├── docs/
│   └── PROJECT_CONTEXT.md    # Memoria completa del proyecto, decisiones y canales
├── email-signature/
│   ├── wolftei-signature-carlos.png    # Firma lista como imagen (540×176 px)
│   ├── wolftei-signature-carlos-2x.png # Versión Retina 2x (1080×352 px)
│   ├── signature.html      # Firma HTML lista para clientes con soporte HTML
│   ├── preview.html        # Vista previa interactiva con botón de copiado rápido
│   ├── preview.css         # Estilos de la página de vista previa
│   ├── preview.js          # Lógica de copiado enriquecido (HTML + texto plano)
│   └── README.md           # Guía paso a paso para configurar la firma
├── scripts/
│   ├── brand_generator.py    # Generador automático y CLI desde brand-tokens.json
│   ├── marketing_renderer.py # Renderizador de placas, highlights y flyer 4:5
│   └── update_context.py     # Sincronizador automático de AGENTS.md y memoria del repo
├── social/
│   ├── covers/             # Portadas de LinkedIn, Facebook y GitHub Social Preview
│   ├── flyers/             # Flyer comercial 4:5 para WhatsApp y redes
│   ├── highlights/         # 5 portadas 9:16 para Historias Destacadas de Instagram
│   ├── posts/              # Placa de presentación + 6 placas de servicios (1080×1080)
│   └── wolftei-avatar-navy-1024.png # Avatar oficial en azul marino + halo cian
├── tests/                  # Suite de validación automática de assets, firma y seguridad
├── AGENTS.md               # Contexto automático descubierto por Antigravity en cualquier PC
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

## Continuidad entre PCs y contexto automático

Al clonar este repositorio en una nueva PC:

1. Activá el hook local de sincronización automática (una sola vez por clon):

```bash
git config core.hooksPath .githooks
```

2. Al abrir la carpeta en Antigravity, el archivo `AGENTS.md` se carga automáticamente con todas las reglas, canales configurados, historial de commits y puntero a `docs/PROJECT_CONTEXT.md`.
3. Cada `git commit` local y cada `git push` a `main` ejecutan `scripts/update_context.py` para mantener el contexto al día.

---

## Validación y regeneración automática

Para regenerar todos los banners, portadas, avatares, placas y flyer a partir de `brand/brand-tokens.json`:

```bash
python scripts/brand_generator.py
```

Para crear una placa cuadrada puntual (`1080×1080`) desde CLI sin editar código:

```bash
python scripts/brand_generator.py --post "Nuevo Lanzamiento" --subtitle "Descripción breve." --tag "NOVEDAD" --bullets "Punto 1" "Punto 2" --icon code
```

Para verificar que todos los activos, tokens, enlaces, colores y la firma cumplen con los estándares del repositorio:

```bash
python -m unittest discover -s tests -v
```
