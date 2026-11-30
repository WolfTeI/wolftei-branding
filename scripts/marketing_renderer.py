"""
Renderizador modular de piezas de marketing para WolfTeI.

Genera placas cuadradas de servicios (1080x1080), portadas para Historias
Destacadas de Instagram (1080x1920) y flyers comerciales 4:5 (1080x1350)
consumiendo la configuración centralizada de `brand/brand-tokens.json`.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image, ImageDraw, ImageFont

if TYPE_CHECKING:
    from brand_generator import WolfTeIBrandGenerator


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: float,
) -> list[str]:
    """Divide un texto en líneas que no superen `max_width` píxeles."""
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def draw_tech_icon(
    canvas: Image.Image,
    icon_name: str,
    cx: int,
    cy: int,
    size: int,
    primary_rgb: tuple[int, int, int],
    accent_rgb: tuple[int, int, int],
) -> None:
    """Dibuja un ícono vectorial geométrico anti-aliased (supersampling 2x)."""
    ss = 2
    box = size * ss
    layer = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w = max(4, int(box * 0.065))
    p_col = (*primary_rgb, 255)
    a_col = (*accent_rgb, 255)
    m = int(box * 0.14)
    hi = box - m

    if icon_name == "web":
        d.rounded_rectangle([(m, m + int(box * 0.06)), (hi, hi - int(box * 0.06))], radius=18, outline=p_col, width=w)
        y_bar = m + int(box * 0.22)
        d.line([(m, y_bar), (hi, y_bar)], fill=a_col, width=w)
        for idx in range(3):
            dx = m + int(box * (0.11 + idx * 0.08))
            dy = m + int(box * 0.14)
            d.ellipse((dx - 4, dy - 4, dx + 4, dy + 4), fill=a_col)
        d.line([(int(box * 0.34), int(box * 0.56)), (int(box * 0.66), int(box * 0.56))], fill=a_col, width=w)
        d.line([(int(box * 0.34), int(box * 0.69)), (int(box * 0.56), int(box * 0.69))], fill=p_col, width=w)
    elif icon_name == "layers":
        mid = box // 2
        d.polygon([(mid, m), (hi, int(box * 0.34)), (mid, int(box * 0.52)), (m, int(box * 0.34))], outline=p_col, width=w)
        d.line([(m, int(box * 0.52)), (mid, int(box * 0.70)), (hi, int(box * 0.52))], fill=a_col, width=w, joint="curve")
        d.line([(m, int(box * 0.68)), (mid, int(box * 0.86)), (hi, int(box * 0.68))], fill=p_col, width=w, joint="curve")
    elif icon_name == "desktop":
        d.rounded_rectangle([(m, m + 6), (hi, int(box * 0.70))], radius=16, outline=p_col, width=w)
        d.line([(int(box * 0.50), int(box * 0.70)), (int(box * 0.50), int(box * 0.84))], fill=a_col, width=w)
        d.line([(int(box * 0.30), int(box * 0.84)), (int(box * 0.70), int(box * 0.84))], fill=p_col, width=w)
        d.line([(int(box * 0.34), int(box * 0.44)), (int(box * 0.44), int(box * 0.54)), (int(box * 0.66), int(box * 0.32))], fill=a_col, width=w, joint="curve")
    elif icon_name == "mobile":
        lx, rx = int(box * 0.28), int(box * 0.72)
        d.rounded_rectangle([(lx, m), (rx, hi)], radius=22, outline=p_col, width=w)
        d.line([(lx + 10, int(box * 0.28)), (rx - 10, int(box * 0.28))], fill=a_col, width=max(3, w - 2))
        d.line([(int(box * 0.43), int(box * 0.78)), (int(box * 0.57), int(box * 0.78))], fill=a_col, width=w)
    elif icon_name == "shield":
        mid = box // 2
        pts = [(mid, m), (hi - 6, int(box * 0.26)), (int(box * 0.78), int(box * 0.66)), (mid, hi), (int(box * 0.22), int(box * 0.66)), (m + 6, int(box * 0.26))]
        d.polygon(pts, outline=p_col, width=w)
        d.line([(int(box * 0.36), int(box * 0.51)), (int(box * 0.47), int(box * 0.62)), (int(box * 0.66), int(box * 0.40))], fill=a_col, width=w, joint="curve")
    elif icon_name == "erp":
        nodes = [(box // 2, m + 10), (m + 14, hi - 14), (hi - 14, hi - 14)]
        for i in range(3):
            d.line([nodes[i], nodes[(i + 1) % 3]], fill=a_col, width=w)
        nr = int(box * 0.11)
        for nx, ny in nodes:
            d.ellipse((nx - nr, ny - nr, nx + nr, ny + nr), fill=(12, 24, 74, 255), outline=p_col, width=w)
    elif icon_name == "code":
        d.line([(int(box * 0.36), int(box * 0.30)), (m + 4, box // 2), (int(box * 0.36), int(box * 0.70))], fill=p_col, width=w, joint="curve")
        d.line([(int(box * 0.64), int(box * 0.30)), (hi - 4, box // 2), (int(box * 0.64), int(box * 0.70))], fill=p_col, width=w, joint="curve")
        d.line([(int(box * 0.56), int(box * 0.24)), (int(box * 0.44), int(box * 0.76))], fill=a_col, width=w)
    else:  # contact
        d.rounded_rectangle([(m, m + 8), (hi, int(box * 0.72))], radius=22, outline=p_col, width=w)
        d.polygon([(int(box * 0.30), int(box * 0.72)), (int(box * 0.26), int(box * 0.88)), (int(box * 0.46), int(box * 0.72))], fill=a_col)
        for idx in range(3):
            dx = int(box * (0.34 + idx * 0.16))
            dy = int(box * 0.44)
            dr = max(8, int(box * 0.04))
            d.ellipse((dx - dr, dy - dr, dx + dr, dy + dr), fill=a_col)

    resized = layer.resize((size, size), Image.Resampling.LANCZOS)
    canvas.alpha_composite(resized, (cx - size // 2, cy - size // 2))


def render_service_post(
    gen: WolfTeIBrandGenerator,
    width: int,
    height: int,
    dest_path: Path,
    *,
    tag: str,
    title: str,
    subtitle: str,
    bullets: list[str],
    icon: str = "layers",
) -> Path:
    """Renderiza una placa cuadrada de servicio o post informativo (1080x1080)."""
    from brand_generator import _save_image, hex_to_rgb

    colors = gen.tokens["colors"]
    brand = gen.tokens["brand"]

    bg_rgb = hex_to_rgb(colors["darkCanvas"])
    cyan_rgb = hex_to_rgb(colors["accentCyan"])
    cyan_light_rgb = hex_to_rgb(colors["accentCyanLight"])
    deep_glow_rgb = hex_to_rgb(colors["darkGlowDeep"])
    white_rgb = hex_to_rgb(colors["textLight"])
    muted_rgb = hex_to_rgb(colors["textLightMuted"])

    canvas = Image.new("RGBA", (width, height), (*bg_rgb, 255))
    s = min(width, height) / 1080
    gen._add_glow(canvas, int(210 * s), int(210 * s), int(320 * s), int(260 * s), deep_glow_rgb, 110, max(8, int(95 * s)))
    gen._add_glow(canvas, width - int(160 * s), height - int(180 * s), int(260 * s), int(260 * s), cyan_rgb, 60, max(8, int(100 * s)))

    draw = ImageDraw.Draw(canvas)
    pad = int(78 * s)

    # Cabecera superior: logo + WolfTeI bicolor + dominio
    logo_sz = max(24, int(78 * s))
    logo_sm = gen.logo_master.resize((logo_sz, logo_sz), Image.Resampling.LANCZOS)
    gen._add_glow(canvas, pad + logo_sz // 2, int(101 * s), int(56 * s), int(56 * s), cyan_rgb, 75, max(4, int(20 * s)))
    canvas.alpha_composite(logo_sm, (pad, int(62 * s)))
    draw = ImageDraw.Draw(canvas)

    f_header_brand = gen._font(gen.display_font_path, max(16, int(42 * s)))
    gen._draw_bicolor_brand(draw, pad + int(98 * s), int(76 * s), f_header_brand)

    f_url = gen._font(gen.body_semibold_path, max(11, int(23 * s)))
    url_w = draw.textlength(brand["websiteDisplay"], font=f_url)
    draw.text((width - pad - url_w, int(88 * s)), brand["websiteDisplay"], font=f_url, fill=(*cyan_light_rgb, 255))

    draw.line([(pad, int(174 * s)), (width - pad, int(174 * s))], fill=(*cyan_rgb, 115), width=max(1, int(2 * s)))

    # Tag pill + ícono geométrico a la derecha
    f_tag = gen._font(gen.body_semibold_path, max(10, int(21 * s)))
    tag_w = draw.textlength(tag, font=f_tag)
    draw.rounded_rectangle(
        [(pad, int(224 * s)), (pad + tag_w + int(34 * s), int(266 * s))],
        radius=max(8, int(20 * s)),
        fill=(12, 24, 74, 255),
        outline=(*cyan_rgb, 190),
        width=max(1, int(2 * s)),
    )
    draw.text((pad + int(17 * s), int(231 * s)), tag, font=f_tag, fill=(*cyan_light_rgb, 255))

    icon_sz = max(32, int(104 * s))
    draw_tech_icon(canvas, icon, width - pad - int(54 * s), int(266 * s), icon_sz, white_rgb, cyan_rgb)
    draw = ImageDraw.Draw(canvas)

    # Título principal y bajada
    f_title = gen._font(gen.display_font_path, max(20, int(60 * s)))
    title_lines = wrap_text(draw, title, f_title, width - pad * 2 - int(140 * s))
    ty = int(304 * s)
    for line in title_lines[:2]:
        draw.text((pad, ty), line, font=f_title, fill=(*white_rgb, 255))
        ty += int(70 * s)

    f_sub = gen._font(gen.body_regular_path, max(12, int(30 * s)))
    sub_lines = wrap_text(draw, subtitle, f_sub, width - pad * 2)
    sy = ty + int(18 * s)
    for line in sub_lines[:3]:
        draw.text((pad, sy), line, font=f_sub, fill=(*muted_rgb, 255))
        sy += int(42 * s)

    # Bloque de diferenciales / bullets
    if bullets:
        box_top = max(sy + int(36 * s), int(610 * s))
        box_bottom = height - int(150 * s)
        if box_bottom > box_top + int(40 * s):
            draw.rounded_rectangle(
                [(pad, box_top), (width - pad, box_bottom)],
                radius=max(8, int(22 * s)),
                fill=(9, 17, 46, 225),
                outline=(30, 58, 138, 180),
                width=max(1, int(2 * s)),
            )
            f_bul = gen._font(gen.body_semibold_path, max(11, int(27 * s)))
            by = box_top + int(36 * s)
            step = max(int(48 * s), (box_bottom - box_top - int(48 * s)) // max(1, len(bullets)))
            for item in bullets[:3]:
                draw.rounded_rectangle(
                    [(pad + int(30 * s), by + int(8 * s)), (pad + int(40 * s), by + int(28 * s))],
                    radius=max(2, int(4 * s)),
                    fill=(*cyan_rgb, 255),
                )
                draw.text((pad + int(60 * s), by), item, font=f_bul, fill=(*white_rgb, 255))
                by += step

    # Footer consistente
    draw.line([(pad, height - int(108 * s)), (width - pad, height - int(108 * s))], fill=(30, 58, 138, 160), width=1)
    f_foot = gen._font(gen.body_regular_path, max(10, int(22 * s)))
    draw.text((pad, height - int(82 * s)), brand["slogan"], font=f_foot, fill=(*muted_rgb, 255))
    email_w = draw.textlength(brand["email"], font=f_foot)
    draw.text((width - pad - email_w, height - int(82 * s)), brand["email"], font=f_foot, fill=(*cyan_light_rgb, 255))

    _save_image(canvas, dest_path)
    return dest_path


def render_highlight_cover(
    gen: WolfTeIBrandGenerator,
    width: int,
    height: int,
    dest_path: Path,
    *,
    label: str,
    icon: str,
) -> Path:
    """Renderiza una portada vertical 9:16 para Historias Destacadas de Instagram."""
    from brand_generator import _save_image, hex_to_rgb

    colors = gen.tokens["colors"]
    bg_rgb = hex_to_rgb(colors["darkCanvas"])
    cyan_rgb = hex_to_rgb(colors["accentCyan"])
    cyan_light_rgb = hex_to_rgb(colors["accentCyanLight"])
    deep_glow_rgb = hex_to_rgb(colors["darkGlowDeep"])
    white_rgb = hex_to_rgb(colors["textLight"])

    canvas = Image.new("RGBA", (width, height), (*bg_rgb, 255))
    cx, cy = width // 2, height // 2

    gen._add_glow(canvas, cx, cy, 380, 380, deep_glow_rgb, 145, 110)
    gen._add_glow(canvas, cx, cy, 240, 240, cyan_rgb, 90, 65)

    draw = ImageDraw.Draw(canvas)
    ring_r = 260
    draw.ellipse((cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r), fill=(10, 20, 56, 220), outline=(*cyan_rgb, 220), width=6)
    inner_r = 236
    draw.ellipse((cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r), outline=(*cyan_light_rgb, 75), width=2)

    draw_tech_icon(canvas, icon, cx, cy, 250, white_rgb, cyan_rgb)

    draw = ImageDraw.Draw(canvas)
    f_label = gen._font(gen.display_font_path, 48)
    lw = draw.textlength(label, font=f_label)
    draw.text(((width - lw) / 2, cy + 340), label, font=f_label, fill=(*cyan_light_rgb, 255))

    f_brand = gen._font(gen.display_font_path, 36)
    bw = draw.textlength(gen.tokens["brand"]["name"], font=f_brand)
    gen._draw_bicolor_brand(draw, (width - bw) / 2, height - 180, f_brand)

    _save_image(canvas, dest_path)
    return dest_path


def render_whatsapp_flyer(
    gen: WolfTeIBrandGenerator,
    width: int,
    height: int,
    dest_path: Path,
) -> Path:
    """Renderiza el flyer comercial 4:5 (1080x1350) con los 6 servicios y contacto."""
    from brand_generator import _save_image, hex_to_rgb

    colors = gen.tokens["colors"]
    brand = gen.tokens["brand"]
    services = gen.tokens["marketing"]["services"]

    bg_rgb = hex_to_rgb(colors["darkCanvas"])
    cyan_rgb = hex_to_rgb(colors["accentCyan"])
    cyan_light_rgb = hex_to_rgb(colors["accentCyanLight"])
    deep_glow_rgb = hex_to_rgb(colors["darkGlowDeep"])
    white_rgb = hex_to_rgb(colors["textLight"])
    muted_rgb = hex_to_rgb(colors["textLightMuted"])

    canvas = Image.new("RGBA", (width, height), (*bg_rgb, 255))
    gen._add_glow(canvas, width // 2, 160, 420, 220, deep_glow_rgb, 130, 100)
    gen._add_glow(canvas, width // 2, 160, 180, 140, cyan_rgb, 80, 50)

    # Header de marca
    pad = 64
    logo_sz = 128
    canvas.alpha_composite(gen.logo_master.resize((logo_sz, logo_sz), Image.Resampling.LANCZOS), (pad, 58))
    draw = ImageDraw.Draw(canvas)

    f_brand = gen._font(gen.display_font_path, 72)
    gen._draw_bicolor_brand(draw, pad + logo_sz + 28, 66, f_brand)
    f_slog = gen._font(gen.body_regular_path, 26)
    draw.text((pad + logo_sz + 30, 152), brand["slogan"], font=f_slog, fill=(*muted_rgb, 255))

    draw.line([(pad, 218), (width - pad, 218)], fill=(*cyan_rgb, 140), width=2)

    # Grilla 2x3 de servicios
    f_sec = gen._font(gen.body_semibold_path, 22)
    draw.text((pad, 240), "NUESTRAS SOLUCIONES TECNOLÓGICAS", font=f_sec, fill=(*cyan_light_rgb, 255))

    cols, gap_x, gap_y = 2, 26, 24
    card_w = (width - pad * 2 - gap_x) // cols
    card_h = 250
    grid_top = 288

    f_ctitle = gen._font(gen.display_font_path, 28)
    f_cdesc = gen._font(gen.body_regular_path, 21)

    for idx, srv in enumerate(services[:6]):
        col = idx % cols
        row = idx // cols
        x0 = pad + col * (card_w + gap_x)
        y0 = grid_top + row * (card_h + gap_y)

        draw.rounded_rectangle([(x0, y0), (x0 + card_w, y0 + card_h)], radius=18, fill=(9, 18, 52, 235), outline=(30, 58, 138, 190), width=2)
        draw.line([(x0 + 20, y0 + 2), (x0 + 110, y0 + 2)], fill=(*cyan_rgb, 255), width=4)

        draw_tech_icon(canvas, srv["icon"], x0 + 54, y0 + 54, 56, white_rgb, cyan_rgb)
        draw = ImageDraw.Draw(canvas)

        ty = y0 + 96
        for t_line in wrap_text(draw, srv["title"], f_ctitle, card_w - 44)[:2]:
            draw.text((x0 + 22, ty), t_line, font=f_ctitle, fill=(*white_rgb, 255))
            ty += 34

        dy = ty + 8
        card_desc = srv.get("summary") or srv["subtitle"]
        for d_line in wrap_text(draw, card_desc, f_cdesc, card_w - 44)[:3]:
            draw.text((x0 + 22, dy), d_line, font=f_cdesc, fill=(*muted_rgb, 255))
            dy += 27

    # Footer CTA azul marino profundo
    foot_top = height - 210
    draw.rounded_rectangle([(pad, foot_top), (width - pad, height - 48)], radius=20, fill=(12, 24, 74, 255), outline=(*cyan_rgb, 210), width=2)
    f_cta = gen._font(gen.display_font_path, 34)
    cta_txt = "¿Hablamos sobre tu próximo proyecto?"
    cw = draw.textlength(cta_txt, font=f_cta)
    draw.text(((width - cw) / 2, foot_top + 28), cta_txt, font=f_cta, fill=(*white_rgb, 255))

    f_contact = gen._font(gen.body_semibold_path, 25)
    contact_line = f"{brand['websiteDisplay']}   ·   {brand['phone']}   ·   {brand['email']}"
    ctw = draw.textlength(contact_line, font=f_contact)
    draw.text(((width - ctw) / 2, foot_top + 92), contact_line, font=f_contact, fill=(*cyan_light_rgb, 255))

    _save_image(canvas, dest_path)
    return dest_path
