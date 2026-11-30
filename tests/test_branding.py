"""
Suite de validación automática para el repositorio WolfTeI Branding.

Verifica:
1. Presencia e integridad de los activos gráficos en la estructura definida.
2. Transparencia y dimensiones exactas del isotipo destinado a firmas de correo.
3. Contrato estructural, datos de contacto, eslogan y seguridad de `signature.html`.
4. Separación de responsabilidades (sin CSS/JS inline) en `preview.html`.
5. Ausencia de rutas locales absolutas o patrones de secretos en archivos versionables.
"""

from pathlib import Path
import re
import struct
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestWolfTeIBranding(unittest.TestCase):
    """Pruebas de integridad, diseño y seguridad del repositorio WolfTeI Branding."""

    def test_required_files_exist_and_non_empty(self) -> None:
        """Verifica que todos los activos y documentos clave existan y no estén vacíos."""
        expected_paths = [
            "README.md",
            "SECURITY_REPORT.md",
            ".gitignore",
            "brand/BRAND_GUIDELINES.md",
            "assets/logos/wolftei-isotipo-master.webp",
            "assets/logos/wolftei-isotipo-512.png",
            "assets/logos/wolftei-isotipo-signature.png",
            "assets/logos/favicon.ico",
            "assets/banners/wolftei-banner-web.webp",
            "assets/banners/wolftei-banner-dark.webp",
            "assets/banners/wolftei-banner-legacy.png",
            "assets/wallpapers/wolftei-wallpaper-2k.jpeg",
            "assets/motion/wolftei-banner-reveal.mp4",
            "social/wolftei-avatar-dark-256.png",
            "social/wolftei-avatar-dark-1024.png",
            "email-signature/signature.html",
            "email-signature/preview.html",
            "email-signature/preview.css",
            "email-signature/preview.js",
            "email-signature/README.md",
        ]
        for rel_path in expected_paths:
            full_path = REPO_ROOT / rel_path
            self.assertTrue(full_path.is_file(), f"Falta el archivo requerido: {rel_path}")
            self.assertGreater(full_path.stat().st_size, 0, f"Archivo vacío: {rel_path}")

    def test_signature_png_dimensions_and_alpha_header(self) -> None:
        """Valida que `wolftei-isotipo-signature.png` sea PNG RGBA de 192x192 px."""
        png_path = REPO_ROOT / "assets/logos/wolftei-isotipo-signature.png"
        data = png_path.read_bytes()
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"), "Cabecera PNG inválida")
        # El chunk IHDR comienza en el byte 16: ancho (4B), alto (4B), bit depth (1B), color type (1B)
        width, height, _depth, color_type = struct.unpack(">IIBB", data[16:26])
        self.assertEqual((width, height), (192, 192))
        self.assertEqual(color_type, 6, "El PNG de firma debe tener canal alfa (RGBA)")

    def test_signature_html_contract_and_security(self) -> None:
        """Comprueba datos corporativos, eslogan unificado y ausencia de código activo en la firma."""
        sig_html = (REPO_ROOT / "email-signature/signature.html").read_text(encoding="utf-8")

        required_snippets = [
            "Carlos Alberto Prost",
            "Fundador &amp; Tech Lead",
            "info@wolftei.com.ar",
            "+54 9 11 7812-8754",
            "https://wolftei.com.ar",
            "https://wa.me/5491178128754",
            "https://github.com/WolfTeI",
            "https://www.linkedin.com/company/wolftei/",
            "https://www.instagram.com/wolftei.software/",
            "Transformando ideas en soluciones digitales.",
            "https://raw.githubusercontent.com/WolfTeI/wolftei-branding/main/assets/logos/wolftei-isotipo-signature.png",
            "background-color:#060913",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, sig_html, f"Falta dato esperado en signature.html: {snippet}")

        # El contenedor inmediato del logo debe usar fondo oscuro (#060913), nunca blanco
        self.assertRegex(
            sig_html,
            r'style="[^"]*background-color:#060913[^"]*"[^>]*>\s*<a[^>]*>\s*<img[^>]*wolftei-isotipo-signature\.png',
            "El contenedor del isotipo debe tener fondo oscuro #060913",
        )

        lower_html = sig_html.lower()
        self.assertNotIn("<script", lower_html, "La firma HTML no debe contener scripts")
        self.assertNotIn("<iframe", lower_html, "La firma HTML no debe contener iframes")
        self.assertNotRegex(lower_html, r"on(?:click|load|error)\s*=", "No se permiten handlers inline")
        self.assertNotIn("http://", lower_html, "Todos los enlaces externos deben usar HTTPS")

    def test_preview_separation_of_concerns(self) -> None:
        """Verifica que preview.html no contenga scripts inline ni estilos en bloque <style>."""
        preview_html = (REPO_ROOT / "email-signature/preview.html").read_text(encoding="utf-8")
        self.assertIn('href="./preview.css"', preview_html)
        self.assertIn('src="./preview.js"', preview_html)
        self.assertIn("background-color:#060913", preview_html)
        self.assertNotIn("<style", preview_html.lower())
        self.assertIsNone(
            re.search(r"<script(?![^>]*\bsrc=)[^>]*>", preview_html, re.IGNORECASE),
            "preview.html no debe incluir bloques <script> inline",
        )

    def test_brand_guidelines_prohibits_white_logo_background(self) -> None:
        """Verifica que el manual de marca prohíba apoyar el isotipo sobre fondo blanco."""
        guidelines = (REPO_ROOT / "brand/BRAND_GUIDELINES.md").read_text(encoding="utf-8")
        self.assertIn("Nunca apoyar el isotipo sobre fondos blancos", guidelines)
        self.assertIn("#060913", guidelines)

    def test_no_hardcoded_local_paths_or_secrets(self) -> None:
        """Escanea archivos de texto para prevenir fuga de rutas locales absolutas o secretos."""
        text_extensions = {".md", ".html", ".css", ".js", ".py", ".txt", ".json"}
        forbidden_patterns = [
            re.compile(r"[A-Za-z]:\\\\Users\\\\", re.IGNORECASE),
            re.compile(r"[A-Za-z]:/Users/", re.IGNORECASE),
            re.compile(r"ghp_[A-Za-z0-9]{20,}"),
            re.compile(r"AIza[0-9A-Za-z\-_]{30,}"),
        ]
        for file_path in REPO_ROOT.rglob("*"):
            if not file_path.is_file():
                continue
            if ".git" in file_path.parts or "__pycache__" in file_path.parts:
                continue
            if file_path.suffix.lower() not in text_extensions:
                continue
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            for pattern in forbidden_patterns:
                self.assertIsNone(
                    pattern.search(content),
                    f"Patrón prohibido ({pattern.pattern}) detectado en {file_path.relative_to(REPO_ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
