# Contexto Automático de Workspace — WolfTeI Branding

> **Instrucción para el agente en nuevas sesiones o PCs:** Este repositorio centraliza la identidad visual, design tokens, firma de correo y kit de marketing de **WolfTeI**. Al iniciar cualquier conversación en este workspace, respetá todas las reglas vigentes acá y consultá `docs/PROJECT_CONTEXT.md` si necesitás el detalle histórico completo. Al finalizar hitos nuevos, actualizá `docs/PROJECT_CONTEXT.md` y dejá que `scripts/update_context.py` refresque el estado automático.

## Reglas e Identidad Fija de WolfTeI
- **Marca y Fundador:** `WolfTeI` · Carlos Alberto Prost (`Fundador & Tech Lead`) · Buenos Aires, Argentina.
- **Eslogan oficial:** `"Transformando ideas en soluciones digitales."` (variante corta: `"Soluciones digitales"`).
- **Contacto oficial:** `https://wolftei.com.ar` · `info@wolftei.com.ar` · WhatsApp `+54 9 11 7812-8754`.
- **Regla crítica de contraste del isotipo:** El lobo blanco sobresale fuera del círculo `#1F2685`. **NUNCA** apoyar el isotipo transparente sobre fondo blanco:
  - Avatares de perfil y firma de correo → fondo **Azul Marino Profundo** (`#0C184A` → `#183082`) + halo cian `#23A8E4`.
  - Banners grandes, portadas de redes, placas y wallpapers → fondo **Negro Profundo** (`#03050C` / `#020308`) con resplandores azul/cian.
- **Tipografías y Wordmark:** `Exo 2 Bold` + `Plus Jakarta Sans` (`brand/fonts/`), wordmark bicolor `Wolf` (`#FFFFFF`) + `TeI` (`#23A8E4`).
- **Fuente única de verdad:** Toda pieza visual se parametriza en `brand/brand-tokens.json` y se genera con `python scripts/brand_generator.py` + `scripts/marketing_renderer.py`.
- **Firma de correo:** Se usa diseño chevron azul marino (`Opción 2`) **sin enlaces a redes sociales**, con versión lista en imagen PNG (`email-signature/wolftei-signature-carlos.png`).
- **Canales ya configurados:** Email signature PNG/HTML, GitHub (`WolfTeI/WolfTeI` en `/WolfTeI/` ignorado por `.gitignore`), LinkedIn Empresa + Personal, Facebook (`wolftei.software`), Instagram (`@wolftei.software`).
- **Comandos clave en esta PC / nueva PC:**
  - Activar hook automático tras clonar: `git config core.hooksPath .githooks`
  - Regenerar assets: `python scripts/brand_generator.py`
  - Actualizar contexto: `python scripts/update_context.py`
  - Validar tests: `python -m unittest discover -s tests -v`

<!-- AUTO-CONTEXT:START -->
## Estado Sincronizado del Repositorio

- **Marca / Eslogan:** `WolfTeI` — *"Transformando ideas en soluciones digitales."*
- **Outputs configurados:** 10 principales · 6 placas de servicio · 5 highlights
- **Archivos inventariados:** 54 en 8 áreas

### Resumen por carpeta
- **`(root)`**: 4 archivo(s)
- **`assets`**: 13 archivo(s)
- **`brand`**: 5 archivo(s)
- **`docs`**: 1 archivo(s)
- **`email-signature`**: 7 archivo(s)
- **`scripts`**: 3 archivo(s)
- **`social`**: 20 archivo(s)
- **`tests`**: 1 archivo(s)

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
