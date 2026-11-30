# Firma de Correo Corporativa — WolfTeI

Plantilla HTML oficial para correos electrónicos de **Carlos Alberto Prost** (*Fundador & Tech Lead | WolfTeI*).

## Archivos incluidos

* `signature.html`: Código HTML final basado en tablas y CSS inline (compatible con Gmail, Outlook, Apple Mail, Thunderbird y Roundcube). Apunta al isotipo transparente alojado públicamente en este repositorio (`assets/logos/wolftei-isotipo-signature.png`).
* `preview.html` (+ `preview.css` / `preview.js`): Vista previa local con botón **Copiar firma para Gmail / Outlook** que copia la firma enriquecida lista para pegar.

---

## Cómo configurarla

### Opción 1: Gmail / Webmail / Outlook Web (copiar y pegar visual)
1. Abrí `email-signature/preview.html` en tu navegador (o servilo localmente con `python -m http.server` si tu navegador bloquea el portapapeles sobre `file://`).
2. Hacé clic en **Copiar firma para Gmail / Outlook**.
3. En Gmail (`Configuración` → `Ver toda la configuración` → `Firma`) o Outlook, creá una firma nueva y pegá con **Ctrl + V**.
4. Guardá los cambios.

### Opción 2: Thunderbird / Roundcube / Cliente que acepta HTML crudo
1. Abrí `email-signature/signature.html` con tu editor de texto.
2. Copiá todo el bloque `<table>...</table>`.
3. Pegalo en el campo de firma con la opción **Usar HTML** activada.

> **Nota técnica:** Los clientes de correo eliminan las etiquetas `<style>` y hojas de estilo externas por seguridad, por eso `signature.html` utiliza intencionalmente tablas HTML y estilos inline, mientras que `preview.html` mantiene su CSS y JS separados en `preview.css` y `preview.js`.
