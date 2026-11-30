# Firma de Correo Corporativa — WolfTeI

Firma oficial para correos electrónicos de **Carlos Alberto Prost** (*Fundador & Tech Lead | WolfTeI*), disponible tanto en **imagen PNG lista para subir** como en **HTML interactivo**.

## Archivos incluidos

* `wolftei-signature-carlos.png`: **Firma completa en imagen PNG (`540 × 176 px`)** — tamaño real recomendado para subir directo en cualquier cliente de correo o webmail sin editar HTML.
* `wolftei-signature-carlos-2x.png`: **Versión Retina `2x` (`1080 × 352 px`)** para clientes que permiten fijar ancho en `540 px`.
* `signature.html`: Versión HTML basada en tablas y CSS inline (para clientes que acepten firma HTML).
* `preview.html` (+ `preview.css` / `preview.js`): Vista previa local con botón de copiado enriquecido.

---

## Cómo configurarla

### Opción 1 (Recomendada / Universal): Subir como imagen PNG
Ideal si tu cliente de correo o webmail bloquea pegar HTML por seguridad:

1. Abrí la configuración de firma de tu correo (Gmail, Webmail/Roundcube, Outlook, Zoho, etc.).
2. Hacé clic en el ícono de **Insertar imagen** y subí el archivo **`email-signature/wolftei-signature-carlos.png`**.
3. *(Opcional)* Seleccioná la imagen insertada, tocá el ícono de **Enlace** y pegá `https://wolftei.com.ar`.
4. Guardá los cambios.

### Opción 2: Gmail / Outlook Web (copiar y pegar visual)
1. Levantá un servidor local en la raíz del repo (`python -m http.server`) y abrí `http://localhost:8000/email-signature/preview.html`.
2. Hacé clic en **Copiar firma para Gmail / Outlook** y pegala con **Ctrl + V** en el editor de firma.

### Opción 3: Thunderbird / Roundcube con soporte HTML crudo
1. Abrí `email-signature/signature.html`, copiá el bloque `<table>...</table>` y pegalo en modo **HTML**.
