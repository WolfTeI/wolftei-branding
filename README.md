# WolfTeI Branding

Repositorio centralizado de identidad visual, activos gráficos, lineamientos de marca y plantillas corporativas de **WolfTeI**.

> **"Transformando ideas en soluciones digitales."**

---

## Estructura del repositorio

```text
wolftei-branding/
├── assets/
│   ├── logos/              # Isotipo master transparente (.webp), variantes .png y favicon.ico
│   ├── banners/            # Banners web, dark y referencia histórica
│   ├── wallpapers/         # Fondos de pantalla corporativos (2K)
│   └── motion/             # Video animado del banner institucional (.mp4)
├── brand/
│   └── BRAND_GUIDELINES.md # Paleta oficial, tipografías, eslogan y reglas de uso
├── email-signature/
│   ├── wolftei-signature-carlos.png    # Firma lista como imagen (540×176 px)
│   ├── wolftei-signature-carlos-2x.png # Versión Retina 2x (1080×352 px)
│   ├── signature.html      # Firma HTML lista para clientes con soporte HTML
│   ├── preview.html        # Vista previa interactiva con botón de copiado rápido
│   ├── preview.css         # Estilos de la página de vista previa
│   ├── preview.js          # Lógica de copiado enriquecido (HTML + texto plano)
│   └── README.md           # Guía paso a paso para configurar la firma
├── social/                 # Avatares optimizados con fondo oscuro para fotos de perfil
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

## Validación local

Para verificar que todos los activos, enlaces, colores y la firma HTML cumplen con los estándares del repositorio:

```bash
python -m unittest discover -s tests -v
```
