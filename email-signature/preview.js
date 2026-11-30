/**
 * Archivo: email-signature/preview.js
 * Descripción: Módulo Singleton encargado de copiar la firma corporativa de WolfTeI
 * al portapapeles como HTML enriquecido (reemplazando la ruta local por la URL
 * pública de GitHub) y texto plano de respaldo.
 */

const PUBLIC_LOGO_URL =
  'https://raw.githubusercontent.com/WolfTeI/wolftei-branding/main/assets/logos/wolftei-isotipo-signature.png';

const LOCAL_LOGO_RELATIVE = '../assets/logos/wolftei-isotipo-signature.png';

/**
 * Servicio Singleton para gestionar la vista previa y copiado de la firma.
 */
class SignaturePreviewService {
  /**
   * Construye el servicio enlazando los elementos del DOM requeridos.
   * @throws {Error} Si no existen los nodos esperados en el documento.
   */
  constructor() {
    this.previewNode = document.getElementById('signature-preview');
    this.copyButton = document.getElementById('copy-signature-btn');
    this.statusNode = document.getElementById('copy-status');
  }

  /**
   * Inicializa los listeners de la interfaz de forma aislada.
   * @returns {void}
   */
  init() {
    if (!this.previewNode || !this.copyButton || !this.statusNode) {
      return;
    }

    this.copyButton.addEventListener('click', () => {
      void this.copyRichSignature();
    });
  }

  /**
   * Genera el HTML listo para producción reemplazando la ruta relativa local
   * por la URL pública estable alojada en GitHub.
   * @returns {string} HTML serializado de la firma.
   */
  buildProductionHtml() {
    const rawHtml = this.previewNode.innerHTML.trim();
    return rawHtml.replaceAll(LOCAL_LOGO_RELATIVE, PUBLIC_LOGO_URL);
  }

  /**
   * Copia la firma al portapapeles en formato `text/html` y `text/plain`.
   * Contiene errores localmente informando al usuario mediante el nodo de estado.
   * @returns {Promise<void>}
   */
  async copyRichSignature() {
    try {
      const htmlContent = this.buildProductionHtml();
      const plainContent = this.previewNode.innerText.trim();

      if (typeof ClipboardItem !== 'undefined' && navigator.clipboard?.write) {
        const htmlBlob = new Blob([htmlContent], { type: 'text/html' });
        const textBlob = new Blob([plainContent], { type: 'text/plain' });
        await navigator.clipboard.write([
          new ClipboardItem({
            'text/html': htmlBlob,
            'text/plain': textBlob,
          }),
        ]);
      } else if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(htmlContent);
      } else {
        throw new Error('Portapapeles no disponible en este contexto.');
      }

      this.setStatus('Firma copiada. Pegala con Ctrl + V en tu cliente de correo.', false);
    } catch (error) {
      const message = error instanceof Error ? error.message : 'Error inesperado al copiar.';
      this.setStatus(`No se pudo copiar automáticamente (${message}). Seleccioná la firma manualmente y copiá.`, true);
    }
  }

  /**
   * Actualiza el mensaje accesible de estado en pantalla.
   * @param {string} message Texto a mostrar.
   * @param {boolean} isError Indica si corresponde estilo de error.
   * @returns {void}
   */
  setStatus(message, isError) {
    if (!this.statusNode) {
      return;
    }
    this.statusNode.textContent = message;
    this.statusNode.classList.toggle('signature-card__status--error', isError);
  }
}

export const signaturePreviewService = new SignaturePreviewService();
signaturePreviewService.init();
