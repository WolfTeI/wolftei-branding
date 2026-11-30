"""
Generador automatizado de activos visuales para WolfTeI.

Lee la configuración maestra desde `brand/brand-tokens.json` (colores,
tipografías, eslogan, URLs y formatos de salida) y produce de forma
determinística los banners, wallpapers, avatares y portadas de redes.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from marketing_renderer import render_highlight_cover, render_service_post, render_whatsapp_flyer

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TOKENS_PATH = REPO_ROOT / "brand" / "brand-tokens.json"


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convierte un color hexadecimal `#RRGGBB` en una tupla RGB."""
    clean = hex_color.strip().lstrip("#")
    if len(clean) != 6:
        raise ValueError(f"Color hexadecimal inválido: {hex_color}")
    return (int(clean[0:2], 16), int(clean[2:4], 16), int(clean[4:6], 16))


def _save_image(image: Image.Image, dest_path: Path) -> None:
    """Guarda una imagen RGBA/RGB en formato PNG, WebP o JPEG creando directorios."""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    suffix = dest_path.suffix.lower()
    rgb_image = image.convert("RGB")
    if suffix == ".webp":
        rgb_image.save(dest_path, format="WEBP", quality=92, method=6)
    elif suffix in {".jpg", ".jpeg"}:
        rgb_image.save(dest_path, format="JPEG", quality=94, optimize=True)
    else:
        rgb_image.save(dest_path, format="PNG", optimize=True)


class WolfTeIBrandGenerator:
    """Servicio generador basado en `brand-tokens.json` para piezas oficiales WolfTeI."""

    def __init__(self, tokens_path: Path = DEFAULT_TOKENS_PATH, root_dir: Path = REPO_ROOT) -> None:
        """Carga tokens de diseño, fuentes tipográficas y el isotipo maestro."""
        self.root_dir = root_dir
        self.tokens_path = tokens_path
        self.tokens: dict[str, Any] = json.loads(tokens_path.read_text(encoding="utf-8"))

        logo_rel = self.tokens["assets"]["logoMaster"]
        self.logo_master = Image.open(self.root_dir / logo_rel).convert("RGBA")

        typo = self.tokens["typography"]
        self.display_font_path = str(self.root_dir / typo["display"]["file"])
        self.body_regular_path = str(self.root_dir / typo["body"]["regularFile"])
        self.body_semibold_path = str(self.root_dir / typo["body"]["semiBoldFile"])

    def _font(self, path: str, size: int) -> ImageFont.FreeTypeFont:
        """Carga una fuente TrueType con un tamaño mínimo seguro de 10 px."""
        return ImageFont.truetype(path, max(10, int(size)))

    def _fit_font_size(
        self,
        draw: ImageDraw.ImageDraw,
        text: str,
        font_path: str,
        initial_size: int,
        max_width: float,
    ) -> ImageFont.FreeTypeFont:
        """Reduce progresivamente el tamaño de fuente hasta que el texto quepa en `max_width`."""
        size = initial_size
        while size > 12:
            font = self._font(font_path, size)
            if draw.textlength(text, font=font) <= max_width:
                return font
            size -= 2
        return self._font(font_path, 12)

    @staticmethod
    def _add_glow(
        canvas: Image.Image,
        cx: int,
        cy: int,
        rx: int,
        ry: int,
        rgb: tuple[int, int, int],
        alpha: int,
        blur: int,
    ) -> None:
        """Compone un resplandor elíptico suave detrás de un elemento focal."""
        glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(*rgb, alpha))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=max(1, blur)))
        canvas.alpha_composite(glow)

    def _draw_bicolor_brand(
        self,
        draw: ImageDraw.ImageDraw,
        x: float,
        y: float,
        font: ImageFont.FreeTypeFont,
    ) -> None:
        """Dibuja el wordmark `WolfTeI` bicolor (`Wolf` blanco + `TeI` cian)."""
        brand = self.tokens["brand"]
        colors = self.tokens["colors"]
        prefix = brand["prefix"]
        suffix = brand["suffix"]
        white = (*hex_to_rgb(colors["textLight"]), 255)
        cyan = (*hex_to_rgb(colors["accentCyan"]), 255)

        draw.text((x, y), prefix, font=font, fill=white)
        prefix_w = draw.textlength(prefix, font=font)
        draw.text((x + prefix_w, y), suffix, font=font, fill=cyan)

    def render_horizontal_banner(
        self,
        width: int,
        height: int,
        dest_path: Path,
        *,
        show_url: bool = True,
        left_safe_padding_ratio: float = 0.11,
    ) -> Path:
        """Genera banners y portadas horizontales (Layout 1: fondo negro + Exo 2 bicolor)."""
        colors = self.tokens["colors"]
        brand = self.tokens["brand"]

        bg_rgb = hex_to_rgb(colors["darkCanvas"])
        cyan_rgb = hex_to_rgb(colors["accentCyan"])
        cyan_light_rgb = hex_to_rgb(colors["accentCyanLight"])
        deep_glow_rgb = hex_to_rgb(colors["darkGlowDeep"])
        logo_blue_rgb = hex_to_rgb(colors["logoCircle"])
        slogan_rgb = hex_to_rgb(colors["textLightMuted"])

        canvas = Image.new("RGBA", (width, height), (*bg_rgb, 255))
        aspect = width / max(1, height)

        # Escala adaptativa según si es formato apaisado estándar o ultra-wide (ej. LinkedIn 1128x191)
        logo_ratio = 0.72 if aspect >= 3.5 else (0.56 if aspect >= 2.2 else 0.44)
        logo_size = min(int(height * logo_ratio), int(width * 0.24))

        logo_x = int(width * left_safe_padding_ratio)
        logo_y = (height - logo_size) // 2
        cx = logo_x + logo_size // 2
        cy = height // 2

        self._add_glow(canvas, cx, cy, int(logo_size * 1.05), int(logo_size * 0.90), deep_glow_rgb, 125, max(12, logo_size // 3))
        self._add_glow(canvas, cx, cy, int(logo_size * 0.62), int(logo_size * 0.62), cyan_rgb, 90, max(8, logo_size // 6))
        self._add_glow(canvas, int(width * 0.78), int(height * 0.22), int(width * 0.26), int(height * 0.28), logo_blue_rgb, 70, max(16, height // 6))

        gap = max(24, int(logo_size * 0.22))
        text_x = logo_x + logo_size + gap
        right_margin = int(width * 0.05)
        max_text_w = max(120, width - text_x - right_margin)

        draw = ImageDraw.Draw(canvas)
        brand_init = int(height * (0.31 if aspect >= 3.5 else (0.23 if aspect >= 2.2 else 0.175)))
        f_brand = self._fit_font_size(draw, brand["name"], self.display_font_path, brand_init, max_text_w * 0.85)
        f_slog = self._fit_font_size(draw, brand["slogan"], self.body_regular_path, max(14, int(f_brand.size * 0.28)), max_text_w)
        f_url = self._font(self.body_semibold_path, max(12, int(f_slog.size * 0.74)))

        brand_bbox = draw.textbbox((0, 0), brand["name"], font=f_brand)
        brand_h = brand_bbox[3] - brand_bbox[1]
        slog_bbox = draw.textbbox((0, 0), brand["slogan"], font=f_slog)
        slog_h = slog_bbox[3] - slog_bbox[1]
        url_bbox = draw.textbbox((0, 0), brand["websiteDisplay"], font=f_url)
        url_h = url_bbox[3] - url_bbox[1]

        sp1 = max(6, int(brand_h * 0.20))
        sp2 = max(10, int(brand_h * 0.24)) if show_url else 0
        total_text_h = brand_h + sp1 + slog_h + (sp2 + url_h + 10 if show_url else 0)
        text_top = (height - total_text_h) // 2

        # Destello horizontal sutil debajo del eslogan (respetando la legibilidad del texto)
        line_y = text_top + brand_h + sp1 + slog_h + max(8, int(brand_h * 0.14))
        line_start_x = max(20, logo_x - int(logo_size * 0.25))
        line_end_x = width - max(20, right_margin // 2)

        flare = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(flare).line(
            [(line_start_x, line_y), (line_end_x, line_y)],
            fill=(*cyan_rgb, 130),
            width=max(2, height // 220),
        )
        flare = flare.filter(ImageFilter.GaussianBlur(radius=3))
        canvas.alpha_composite(flare)

        draw = ImageDraw.Draw(canvas)
        draw.line([(line_start_x + 12, line_y), (line_end_x - 12, line_y)], fill=(*cyan_light_rgb, 155), width=1)

        logo_resized = self.logo_master.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        canvas.alpha_composite(logo_resized, (logo_x, logo_y))

        self._draw_bicolor_brand(draw, text_x, text_top - brand_bbox[1], f_brand)
        slog_y = text_top + brand_h + sp1 - slog_bbox[1]
        draw.text((text_x + 2, slog_y), brand["slogan"], font=f_slog, fill=(*slogan_rgb, 255))

        if show_url:
            url_y = line_y + max(8, int(brand_h * 0.12)) - url_bbox[1]
            draw.text((text_x + 2, url_y), brand["websiteDisplay"], font=f_url, fill=(*cyan_light_rgb, 255))

        _save_image(canvas, dest_path)
        return dest_path

    def render_centered_hero(
        self,
        width: int,
        height: int,
        dest_path: Path,
        *,
        show_url: bool = True,
    ) -> Path:
        """Genera composiciones centradas (Layout 3: wallpaper 2K y placa cuadrada)."""
        colors = self.tokens["colors"]
        brand = self.tokens["brand"]

        bg_rgb = hex_to_rgb(colors["darkHeroCanvas"])
        cyan_rgb = hex_to_rgb(colors["accentCyan"])
        cyan_light_rgb = hex_to_rgb(colors["accentCyanLight"])
        deep_glow_rgb = hex_to_rgb(colors["darkGlowDeep"])
        slogan_rgb = hex_to_rgb(colors["textLightMuted"])

        canvas = Image.new("RGBA", (width, height), (*bg_rgb, 255))
        unit = min(width, height)

        logo_size = int(unit * 0.34)
        draw = ImageDraw.Draw(canvas)
        f_brand = self._fit_font_size(draw, brand["name"], self.display_font_path, int(unit * 0.145), width * 0.80)
        f_slog = self._fit_font_size(draw, brand["slogan"], self.body_regular_path, int(unit * 0.043), width * 0.86)
        f_url = self._font(self.body_semibold_path, max(14, int(f_slog.size * 0.72)))

        brand_bbox = draw.textbbox((0, 0), brand["name"], font=f_brand)
        brand_h = brand_bbox[3] - brand_bbox[1]
        slog_bbox = draw.textbbox((0, 0), brand["slogan"], font=f_slog)
        slog_h = slog_bbox[3] - slog_bbox[1]
        url_bbox = draw.textbbox((0, 0), brand["websiteDisplay"], font=f_url)
        url_h = url_bbox[3] - url_bbox[1]

        gap_logo_brand = int(unit * 0.045)
        gap_brand_line = int(unit * 0.045)
        gap_line_slog = int(unit * 0.042)
        gap_slog_url = int(unit * 0.032) if show_url else 0

        total_h = logo_size + gap_logo_brand + brand_h + gap_brand_line + gap_line_slog + slog_h + (gap_slog_url + url_h if show_url else 0)
        top_y = (height - total_h) // 2

        cx = width // 2
        logo_cy = top_y + logo_size // 2
        self._add_glow(canvas, cx, logo_cy, int(logo_size * 1.15), int(logo_size * 0.90), deep_glow_rgb, 130, max(16, logo_size // 3))
        self._add_glow(canvas, cx, logo_cy, int(logo_size * 0.62), int(logo_size * 0.62), cyan_rgb, 95, max(10, logo_size // 6))

        line_y = top_y + logo_size + gap_logo_brand + brand_h + gap_brand_line
        line_half = int(min(width * 0.24, unit * 0.30))
        bar = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(bar).line([(cx - line_half, line_y), (cx + line_half, line_y)], fill=(*cyan_rgb, 165), width=max(2, unit // 220))
        bar = bar.filter(ImageFilter.GaussianBlur(radius=3))
        canvas.alpha_composite(bar)

        draw = ImageDraw.Draw(canvas)
        draw.line([(cx - int(line_half * 0.86), line_y), (cx + int(line_half * 0.86), line_y)], fill=(*cyan_light_rgb, 220), width=max(1, unit // 480))

        logo_resized = self.logo_master.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        canvas.alpha_composite(logo_resized, (cx - logo_size // 2, top_y))

        brand_w = draw.textlength(brand["name"], font=f_brand)
        brand_x = (width - brand_w) / 2
        brand_y = top_y + logo_size + gap_logo_brand - brand_bbox[1]
        self._draw_bicolor_brand(draw, brand_x, brand_y, f_brand)

        slog_w = draw.textlength(brand["slogan"], font=f_slog)
        slog_y = line_y + gap_line_slog - slog_bbox[1]
        draw.text(((width - slog_w) / 2, slog_y), brand["slogan"], font=f_slog, fill=(*slogan_rgb, 255))

        if show_url:
            url_w = draw.textlength(brand["websiteDisplay"], font=f_url)
            url_y = line_y + gap_line_slog + slog_h + gap_slog_url - url_bbox[1]
            draw.text(((width - url_w) / 2, url_y), brand["websiteDisplay"], font=f_url, fill=(*cyan_light_rgb, 255))

        _save_image(canvas, dest_path)
        return dest_path

    def render_navy_avatar(self, size: int, dest_path: Path) -> Path:
        """Genera el avatar de perfil sobre degradado azul marino con halo cian."""
        colors = self.tokens["colors"]
        top_rgb = hex_to_rgb(colors["navyGradient"][0])
        bot_rgb = hex_to_rgb(colors["navyGradient"][1])
        cyan_rgb = hex_to_rgb(colors["accentCyan"])

        canvas = Image.new("RGBA", (size, size))
        draw = ImageDraw.Draw(canvas)
        for y in range(size):
            t = y / max(1, size - 1)
            rgb = tuple(int(top_rgb[i] + (bot_rgb[i] - top_rgb[i]) * t) for i in range(3))
            draw.line([(0, y), (size, y)], fill=(*rgb, 255))

        logo_size = int(size * 0.78)
        cx = size // 2
        self._add_glow(canvas, cx, cx, int(logo_size * 0.56), int(logo_size * 0.56), cyan_rgb, 110, max(14, size // 22))

        logo_resized = self.logo_master.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        offset = (size - logo_size) // 2
        canvas.alpha_composite(logo_resized, (offset, offset))

        _save_image(canvas, dest_path)
        return dest_path

    def generate_all(self) -> list[Path]:
        """Genera todos los artefactos definidos en `outputs` dentro de `brand-tokens.json`."""
        generated: list[Path] = []
        for spec in self.tokens["outputs"].values():
            dest = self.root_dir / spec["path"]
            layout = spec["layout"]
            width, height = spec["size"]
            if layout == "horizontal":
                self.render_horizontal_banner(
                    width,
                    height,
                    dest,
                    show_url=bool(spec.get("showUrl", True)),
                    left_safe_padding_ratio=float(spec.get("leftSafePaddingRatio", 0.11)),
                )
            elif layout == "centered":
                self.render_centered_hero(
                    width,
                    height,
                    dest,
                    show_url=bool(spec.get("showUrl", True)),
                )
            elif layout == "avatar":
                self.render_navy_avatar(width, dest)
            elif layout == "flyer":
                render_whatsapp_flyer(self, width, height, dest)
            else:
                raise ValueError(f"Layout desconocido en brand-tokens.json: {layout}")
            generated.append(dest)

        marketing = self.tokens.get("marketing", {})
        post_w, post_h = marketing.get("servicePostSize", [1080, 1080])
        for srv in marketing.get("services", []):
            dest = self.root_dir / srv["path"]
            render_service_post(
                self,
                post_w,
                post_h,
                dest,
                tag=srv["tag"],
                title=srv["title"],
                subtitle=srv["subtitle"],
                bullets=srv.get("bullets", []),
                icon=srv.get("icon", "layers"),
            )
            generated.append(dest)

        hl_w, hl_h = marketing.get("highlightCoverSize", [1080, 1920])
        for hl in marketing.get("highlights", []):
            dest = self.root_dir / hl["path"]
            render_highlight_cover(
                self,
                hl_w,
                hl_h,
                dest,
                label=hl["label"],
                icon=hl["icon"],
            )
            generated.append(dest)

        return generated


def parse_args() -> argparse.Namespace:
    """Parsea argumentos CLI para regeneración total o creación de un post puntual."""
    parser = argparse.ArgumentParser(description="Generador oficial de identidad WolfTeI.")
    parser.add_argument("--post", help="Título para generar una placa cuadrada 1080x1080 puntual.")
    parser.add_argument("--subtitle", default="", help="Bajada descriptiva de la placa.")
    parser.add_argument("--tag", default="SOLUCIONES DIGITALES", help="Etiqueta superior de la placa.")
    parser.add_argument("--bullets", nargs="*", default=[], help="Hasta 3 puntos clave de la placa.")
    parser.add_argument("--icon", default="layers", help="Ícono geométrico (web, layers, desktop, mobile, shield, erp, code, contact).")
    parser.add_argument("--out", help="Ruta de salida para la placa puntual.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    generator = WolfTeIBrandGenerator()
    if args.post:
        out_path = Path(args.out) if args.out else (REPO_ROOT / "social" / "posts" / "custom-post.png")
        if not out_path.is_absolute():
            out_path = REPO_ROOT / out_path
        render_service_post(
            generator,
            1080,
            1080,
            out_path,
            tag=args.tag,
            title=args.post,
            subtitle=args.subtitle,
            bullets=args.bullets,
            icon=args.icon,
        )
        print("Generated custom post:", out_path)
    else:
        for path in generator.generate_all():
            print("Generated:", path.relative_to(REPO_ROOT))
