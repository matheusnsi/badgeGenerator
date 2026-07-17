"""
Gerador de crachás.

Cria imagens de crachá (PNG) a partir de dados de funcionários, com foto
(placeholder), identificação e código de barras da matrícula.

Reimplementação autoral de uma ferramenta que desenvolvi na indústria
MultiTools. Todos os dados abaixo são fictícios; nada proprietário da
empresa está presente.
"""
from __future__ import annotations

from pathlib import Path

import barcode
from barcode.writer import ImageWriter
from PIL import Image, ImageDraw, ImageFont

# --- Dados fictícios de exemplo ------------------------------------------
EMPLOYEES = [
    {"id": "000123", "name": "Ana Souza", "role": "Operadora de Produção", "dept": "Injeção"},
    {"id": "000124", "name": "Bruno Lima", "role": "Técnico de Qualidade", "dept": "Qualidade"},
    {"id": "000125", "name": "Carla Nunes", "role": "Auxiliar de Logística", "dept": "Expedição"},
]

COMPANY = "INDÚSTRIA MODELO"
OUTPUT_DIR = Path("output")

# Paleta
NAVY = (15, 42, 74)
WHITE = (255, 255, 255)
GRAY = (90, 100, 115)
LIGHT = (238, 241, 245)

WIDTH, HEIGHT = 620, 940


def load_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    """Tenta carregar a DejaVu (vem com o Pillow); cai no padrão se faltar."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(name, size)
    except OSError:
        return ImageFont.load_default()


def make_barcode(value: str) -> Image.Image:
    code128 = barcode.get("code128", value, writer=ImageWriter())
    return code128.render(
        writer_options={"module_height": 8.0, "font_size": 10, "quiet_zone": 2}
    )


def draw_centered(draw: ImageDraw.ImageDraw, text: str, y: int, font, fill) -> None:
    width = draw.textlength(text, font=font)
    draw.text(((WIDTH - width) / 2, y), text, font=font, fill=fill)


def build_badge(emp: dict) -> Image.Image:
    badge = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(badge)

    # Cabeçalho
    draw.rectangle([0, 0, WIDTH, 130], fill=NAVY)
    draw_centered(draw, COMPANY, 48, load_font(34, bold=True), WHITE)

    # Foto (placeholder com iniciais)
    cx, cy, r = WIDTH // 2, 300, 110
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT, outline=NAVY, width=3)
    initials = "".join(part[0] for part in emp["name"].split()[:2]).upper()
    draw_centered(draw, initials, cy - 45, load_font(72, bold=True), NAVY)

    # Identificação
    draw_centered(draw, emp["name"], 450, load_font(40, bold=True), NAVY)
    draw_centered(draw, emp["role"], 505, load_font(26), GRAY)
    draw_centered(draw, f"Setor: {emp['dept']}", 550, load_font(24), GRAY)
    draw_centered(draw, f"Matrícula: {emp['id']}", 588, load_font(24), GRAY)

    # Código de barras
    bc = make_barcode(emp["id"])
    target_w = WIDTH - 120
    ratio = target_w / bc.width
    bc = bc.resize((target_w, int(bc.height * ratio)))
    badge.paste(bc, ((WIDTH - target_w) // 2, 720))

    # Rodapé
    draw.rectangle([0, HEIGHT - 40, WIDTH, HEIGHT], fill=NAVY)
    return badge


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    for emp in EMPLOYEES:
        badge = build_badge(emp)
        path = OUTPUT_DIR / f"cracha_{emp['id']}.png"
        badge.save(path)
        print(f"Crachá gerado: {path}")


if __name__ == "__main__":
    main()
