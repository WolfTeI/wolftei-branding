"""
Suite de validación automática para el repositorio WolfTeI Branding.

Verifica:
1. Presencia e integridad de los activos gráficos, fuentes y generador.
2. Validez estructural de `brand/brand-tokens.json` y dimensiones exactas de cada salida.
3. Transparencia y dimensiones de los PNGs de firma de correo.
4. Contrato estructural, datos de contacto, eslogan y seguridad de `signature.html`.
5. Separación de responsabilidades en `preview.html`.
6. Pruebas unitarias aisladas sobre `scripts/brand_generator.py`.
7. Ausencia de rutas locales absolutas o patrones de secretos en archivos versionables.
"""

import json
from pathlib import Path
import re
import struct
import sys
import tempfile
import unittest

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

from brand_generator import WolfTeIBrandGenerator, hex_to_rgb  # noqa: E402
from marketing_renderer import render_highlight_cover, render_service_post, wrap_text  # noqa: E402
from update_context import replace_auto_block, sync_all_context  # noqa: E402


class TestWolfTeIBranding(unittest.TestCase):
    """Pruebas de integridad, diseño, generación automática y seguridad del repositorio."""

    def test_required_files_exist_and_non_empty(self) -> None:
        """Verifica que todos los activos, tokens, fuentes y documentos clave existan."""
        expected_paths = [
            "README.md",
            "AGENTS.md",
            "SECURITY_REPORT.md",
            ".gitignore",
            ".githooks/pre-commit",
            ".github/workflows/sync-context.yml",
            "docs/PROJECT_CONTEXT.md",
            "brand/BRAND_GUIDELINES.md",
            "brand/brand-tokens.json",
            "brand/fonts/Exo2-Bold.ttf",
            "brand/fonts/PlusJakartaSans-Regular.ttf",
            "brand/fonts/PlusJakartaSans-SemiBold.ttf",
            "scripts/brand_generator.py",
            "scripts/marketing_renderer.py",
            "scripts/update_context.py",
            "assets/logos/wolftei-isotipo-master.webp",
            "assets/logos/wolftei-isotipo-512.png",
            "assets/logos/wolftei-isotipo-signature.png",
            "assets/logos/wolftei-signature-badge.png",
            "assets/logos/favicon.ico",
            "assets/banners/wolftei-banner-web.webp",
            "assets/banners/wolftei-banner-dark.webp",
            "assets/banners/wolftei-banner-legacy.png",
            "assets/wallpapers/wolftei-wallpaper-2k.jpeg",
            "assets/motion/wolftei-banner-reveal.mp4",
            "social/wolftei-avatar-dark-256.png",
            "social/wolftei-avatar-dark-1024.png",
            "email-signature/wolftei-signature-carlos.png",
            "email-signature/wolftei-signature-carlos-2x.png",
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

    def test_brand_tokens_and_generated_output_dimensions(self) -> None:
        """Valida `brand/brand-tokens.json` y comprueba las dimensiones de cada output."""
        tokens = json.loads((REPO_ROOT / "brand/brand-tokens.json").read_text(encoding="utf-8"))

        self.assertEqual(tokens["brand"]["name"], "WolfTeI")
        self.assertEqual(tokens["brand"]["slogan"], "Transformando ideas en soluciones digitales.")
        self.assertEqual(tokens["typography"]["display"]["family"], "Exo 2")
        self.assertEqual(tokens["typography"]["body"]["family"], "Plus Jakarta Sans")
        self.assertEqual(tokens["surfaceRules"]["avatarsAndSignatures"], "navyGradient")
        self.assertEqual(tokens["surfaceRules"]["bannersAndWallpapers"], "darkCanvas")

        for key, spec in tokens["outputs"].items():
            out_path = REPO_ROOT / spec["path"]
            self.assertTrue(out_path.is_file(), f"Falta output generado ({key}): {spec['path']}")
            with Image.open(out_path) as im:
                self.assertEqual(
                    list(im.size),
                    spec["size"],
                    f"Dimensiones incorrectas para {key} ({spec['path']})",
                )

        marketing = tokens["marketing"]
        for srv in marketing["services"]:
            srv_path = REPO_ROOT / srv["path"]
            self.assertTrue(srv_path.is_file(), f"Falta placa de servicio: {srv['path']}")
            with Image.open(srv_path) as im:
                self.assertEqual(list(im.size), marketing["servicePostSize"])

        for hl in marketing["highlights"]:
            hl_path = REPO_ROOT / hl["path"]
            self.assertTrue(hl_path.is_file(), f"Falta portada highlight: {hl['path']}")
            with Image.open(hl_path) as im:
                self.assertEqual(list(im.size), marketing["highlightCoverSize"])

    def test_signature_png_dimensions_and_alpha_header(self) -> None:
        """Valida formato y dimensiones exactas de todos los PNGs generados para firma."""
        expected_pngs = {
            "assets/logos/wolftei-isotipo-signature.png": ((192, 192), 6),
            "assets/logos/wolftei-signature-badge.png": ((304, 352), 6),
            "email-signature/wolftei-signature-carlos.png": ((540, 176), 2),
            "email-signature/wolftei-signature-carlos-2x.png": ((1080, 352), 2),
        }
        for rel_path, (expected_size, expected_color_type) in expected_pngs.items():
            png_path = REPO_ROOT / rel_path
            data = png_path.read_bytes()
            self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"), f"Cabecera PNG inválida: {rel_path}")
            # El chunk IHDR comienza en el byte 16: ancho (4B), alto (4B), bit depth (1B), color type (1B)
            width, height, _depth, color_type = struct.unpack(">IIBB", data[16:26])
            self.assertEqual((width, height), expected_size, f"Dimensiones inesperadas en {rel_path}")
            self.assertEqual(color_type, expected_color_type, f"Color type inesperado en {rel_path}")

    def test_signature_html_contract_and_security(self) -> None:
        """Comprueba datos corporativos, eslogan unificado, ausencia de redes sociales y seguridad."""
        sig_html = (REPO_ROOT / "email-signature/signature.html").read_text(encoding="utf-8")

        required_snippets = [
            "Carlos Alberto Prost",
            "Fundador &amp; Tech Lead",
            "info@wolftei.com.ar",
            "+54 9 11 7812-8754",
            "https://wolftei.com.ar",
            "https://wa.me/5491178128754",
            "Transformando ideas en soluciones digitales.",
            "https://raw.githubusercontent.com/WolfTeI/wolftei-branding/main/assets/logos/wolftei-signature-badge.png",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, sig_html, f"Falta dato esperado en signature.html: {snippet}")

        for removed_social in ("LinkedIn", "Instagram", "Facebook", "GitHub"):
            self.assertNotIn(removed_social, sig_html, f"No deben incluirse redes sociales: {removed_social}")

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
        self.assertIn("wolftei-signature-badge.png", preview_html)
        self.assertNotIn("LinkedIn", preview_html)
        self.assertNotIn("<style", preview_html.lower())
        self.assertIsNone(
            re.search(r"<script(?![^>]*\bsrc=)[^>]*>", preview_html, re.IGNORECASE),
            "preview.html no debe incluir bloques <script> inline",
        )

    def test_brand_guidelines_prohibits_white_logo_background(self) -> None:
        """Verifica que el manual de marca prohíba apoyar el isotipo sobre fondo blanco."""
        guidelines = (REPO_ROOT / "brand/BRAND_GUIDELINES.md").read_text(encoding="utf-8")
        self.assertIn("Nunca apoyar el isotipo sobre fondos blancos", guidelines)
        self.assertIn("#0C184A", guidelines)
        self.assertIn("Exo 2", guidelines)

    def test_brand_generator_unit_helpers(self) -> None:
        """Prueba conversión hexadecimal, manejo de errores y render aislado en directorio temporal."""
        self.assertEqual(hex_to_rgb("#23A8E4"), (35, 168, 228))
        with self.assertRaises(ValueError):
            hex_to_rgb("#123")

        generator = WolfTeIBrandGenerator()
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_out = Path(tmp_dir) / "test_avatar.png"
            generator.render_navy_avatar(128, tmp_out)
            self.assertTrue(tmp_out.is_file())
            with Image.open(tmp_out) as im:
                self.assertEqual(im.size, (128, 128))

            custom_post = Path(tmp_dir) / "custom_post.png"
            render_service_post(
                generator,
                540,
                540,
                custom_post,
                tag="TEST",
                title="Título de Prueba",
                subtitle="Bajada de prueba para validar ajuste de líneas.",
                bullets=["Uno", "Dos"],
                icon="shield",
            )
            self.assertTrue(custom_post.is_file())
            with Image.open(custom_post) as im:
                self.assertEqual(im.size, (540, 540))

            hl_out = Path(tmp_dir) / "highlight.png"
            render_highlight_cover(generator, 270, 480, hl_out, label="TEST", icon="code")
            with Image.open(hl_out) as im:
                self.assertEqual(im.size, (270, 480))

            from PIL import ImageDraw
            dummy_draw = ImageDraw.Draw(Image.new("RGB", (200, 100)))
            self.assertEqual(wrap_text(dummy_draw, "", generator._font(generator.body_regular_path, 16), 100), [""])

    def test_context_sync_and_agents_budget(self) -> None:
        """Valida que `AGENTS.md` respete el límite de 24 KB y `update_context.py` sea idempotente."""
        agents_size = (REPO_ROOT / "AGENTS.md").stat().st_size
        self.assertLess(agents_size, 24000, "AGENTS.md debe mantenerse debajo de 24 KB")

        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_root = Path(tmp_dir)
            (tmp_root / "brand").mkdir()
            (tmp_root / "docs").mkdir()
            (tmp_root / "brand" / "brand-tokens.json").write_text(
                (REPO_ROOT / "brand" / "brand-tokens.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            (tmp_root / "AGENTS.md").write_text(
                "# Test\n<!-- AUTO-CONTEXT:START -->\nold\n<!-- AUTO-CONTEXT:END -->\n",
                encoding="utf-8",
            )
            (tmp_root / "docs" / "PROJECT_CONTEXT.md").write_text(
                "# Context\n<!-- AUTO-CONTEXT:START -->\nold\n<!-- AUTO-CONTEXT:END -->\n",
                encoding="utf-8",
            )

            first_run = sync_all_context(tmp_root)
            self.assertEqual(len(first_run), 2)
            second_run = sync_all_context(tmp_root)
            self.assertEqual(second_run, [], "Una segunda ejecución inmediata debe ser idempotente")

            sample = tmp_root / "sample.md"
            sample.write_text("# Sin marcadores", encoding="utf-8")
            self.assertTrue(replace_auto_block(sample, "contenido"))
            self.assertIn("<!-- AUTO-CONTEXT:START -->", sample.read_text(encoding="utf-8"))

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
