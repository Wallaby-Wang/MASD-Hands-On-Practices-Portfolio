from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw

import precision_annotation as base


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review_previews"
SOURCE = ROOT / "screenshots" / "chapter03_part2_restaurant_app_main.png"
CURRENT = REVIEW / "chapter03_part2_restaurant_large_text_sample_v3.png"
SAMPLE = REVIEW / "chapter03_part2_restaurant_balanced_text_sample_v4.png"
COMPARISON = REVIEW / "chapter03_part2_restaurant_v3_v4_comparison.png"
WORD_SCALE = REVIEW / "chapter03_part2_restaurant_balanced_text_word_scale_preview.png"
QA_LOG = REVIEW / "chapter03_part2_restaurant_balanced_text_sample_v4_qa.txt"

PANEL_WIDTH = 760
CARD_HEIGHT = 330
CARD_X_INSET = 30
CARD_POSITIONS = (290, 700, 1110, 1520)
HEADER_ZONE = (1080, 35, 1840, 220)
FOOTER_ZONE = (1110, 2160, 1810, 2370)


def restaurant_spec():
    original = next(spec for spec in base.SPECS if spec.file == SOURCE.name)
    copy = (
        replace(original.callouts[0], title="Custom app bar", evidence="Centered title and SVG actions.", mechanism="AppBar / actions"),
        replace(original.callouts[1], title="Search input", evidence="Icon and field share one row.", mechanism="Row / Expanded"),
        replace(original.callouts[2], title="Category list", evidence="Asset cards scroll horizontally.", mechanism="ListView.separated"),
        replace(original.callouts[3], title="Diet card", evidence="Model data builds one complete card.", mechanism="DietModel / ListView"),
    )
    return replace(original, callouts=copy)


def large_card(draw: ImageDraw.ImageDraw, item, y: int, panel_x: int):
    x1 = panel_x + CARD_X_INSET
    x2 = panel_x + PANEL_WIDTH - CARD_X_INSET
    y2 = y + CARD_HEIGHT
    draw.rounded_rectangle((x1, y, x2, y2), radius=24, fill=base.CARD, outline=base.CARD_RULE, width=3)
    draw.rounded_rectangle((x1, y, x1 + 10, y2), radius=5, fill=base.RED)

    title_font = base.font(58, True)
    body_font = base.font(48)
    mechanism_font = base.font(42, True)

    number_x = x1 + 28
    title_x = x1 + 112
    draw.text((number_x, y + 24), item.number, fill=base.RED, font=title_font)
    draw.text((title_x, y + 24), item.title, fill=base.INK, font=title_font)

    max_body_width = x2 - x1 - 56
    body_lines = base.wrap(draw, item.evidence, body_font, max_body_width)
    body_y = y + 104
    for line in body_lines:
        draw.text((x1 + 28, body_y), line, fill=base.BODY, font=body_font)
        body_y += 57

    divider_y = y2 - 72
    draw.line((x1 + 28, divider_y, x2 - 28, divider_y), fill=base.CARD_RULE, width=3)
    draw.text((x1 + 28, y2 - 60), item.mechanism, fill=base.RED, font=mechanism_font)
    return (x1, y, x2, y2), body_lines


def validate_text(draw: ImageDraw.ImageDraw, spec, cards):
    title_font = base.font(58, True)
    body_font = base.font(48)
    mechanism_font = base.font(42, True)
    card_width = PANEL_WIDTH - CARD_X_INSET * 2
    title_width = card_width - 140
    body_width = card_width - 56
    messages = []

    for item, (_, body_lines) in zip(spec.callouts, cards):
        measured_title = draw.textlength(item.title, font=title_font)
        measured_mechanism = draw.textlength(item.mechanism, font=mechanism_font)
        if measured_title > title_width:
            raise ValueError(f"Title overflow: {item.title} ({measured_title:.1f}px > {title_width}px)")
        if measured_mechanism > body_width:
            raise ValueError(f"Mechanism overflow: {item.mechanism} ({measured_mechanism:.1f}px > {body_width}px)")
        if len(body_lines) > 2:
            raise ValueError(f"Body exceeds two lines: {item.evidence}")
        if any(draw.textlength(line, font=body_font) > body_width for line in body_lines):
            raise ValueError(f"Body line overflow: {item.evidence}")
        messages.append(
            f"PASS {item.number}: title {measured_title:.0f}px; body {len(body_lines)} line(s); mechanism {measured_mechanism:.0f}px"
        )

    card_boxes = [card[0] for card in cards]
    for first, second in zip(card_boxes, card_boxes[1:]):
        if base.intersects(first, second):
            raise ValueError("Large evidence cards overlap")
    if base.intersects(HEADER_ZONE, card_boxes[0]):
        raise ValueError("Header overlaps first evidence card")
    if base.intersects(FOOTER_ZONE, card_boxes[-1]):
        raise ValueError("Footer overlaps final evidence card")
    messages.append("PASS layout: header, four cards, and footer do not overlap")
    return messages


def build_sample():
    REVIEW.mkdir(parents=True, exist_ok=True)
    spec = restaurant_spec()
    source = Image.open(SOURCE).convert("RGB")
    base.validate(spec, source.width, source.height)

    panel_x = source.width
    canvas = Image.new("RGB", (source.width + PANEL_WIDTH, source.height), base.PANEL)
    canvas.paste(source, (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((panel_x, 0, panel_x + 4, source.height), fill="#9FC5E0")

    draw.text((panel_x + 30, 40), "Chapter 3 Part 2", fill=base.RED, font=base.font(44, True))
    draw.text((panel_x + 30, 88), "Evidence", fill=base.INK, font=base.font(80, True))
    draw.text((panel_x + 30, 166), "Restaurant home screen", fill=base.MUTED, font=base.font(46))

    cards = []
    for item, card_y in zip(spec.callouts, CARD_POSITIONS):
        if item.radius:
            draw.rounded_rectangle(item.box, radius=item.radius, outline=base.RED, width=4)
        else:
            draw.rectangle(item.box, outline=base.RED, width=4)
        base.draw_badge(draw, item)
        cards.append(large_card(draw, item, card_y, panel_x))

    footer = FOOTER_ZONE
    draw.rounded_rectangle(footer, radius=22, fill="#0E2B45", outline=base.CARD_RULE, width=3)
    draw.text((footer[0] + 28, footer[1] + 30), "Verified on Pixel 7", fill=base.WHITE, font=base.font(40, True))
    draw.text((footer[0] + 28, footer[1] + 92), "Flutter UI and supplied assets", fill="#C9DDEA", font=base.font(36))

    messages = validate_text(draw, spec, cards)
    if canvas.size != (1840, 2400):
        raise ValueError(f"Unexpected sample size: {canvas.size}")
    messages.append("PASS canvas: 1840x2400; original 1080x2400 UI retained without cropping")
    canvas.save(SAMPLE, optimize=True)
    return canvas, messages


def build_comparison(sample: Image.Image):
    current = Image.open(CURRENT).convert("RGB")
    target_height = 1200
    current_width = round(current.width * target_height / current.height)
    sample_width = round(sample.width * target_height / sample.height)
    current = current.resize((current_width, target_height), Image.Resampling.LANCZOS)
    sample = sample.resize((sample_width, target_height), Image.Resampling.LANCZOS)

    gap = 42
    top = 78
    canvas = Image.new("RGB", (current_width + sample_width + gap * 3, target_height + 120), base.WHITE)
    draw = ImageDraw.Draw(canvas)
    draw.text((gap, 24), "Large-text v3", fill=base.INK, font=base.font(32, True))
    sample_x = current_width + gap * 2
    draw.text((sample_x, 24), "Balanced-text v4", fill=base.RED, font=base.font(32, True))
    canvas.paste(current, (gap, top))
    canvas.paste(sample, (sample_x, top))
    canvas.save(COMPARISON, optimize=True)


def write_outputs(sample: Image.Image, messages):
    half = sample.resize((sample.width // 2, sample.height // 2), Image.Resampling.LANCZOS)
    half.save(WORD_SCALE, optimize=True)
    lines = [
        "Restaurant balanced-text sample V4 QA",
        "Formal annotated screenshots changed: No",
        "Word document changed: No",
        "Typography: chapter 44px; title 80px; subtitle 46px; card 58/48/42px; footer 40/36px",
        "",
        *messages,
    ]
    QA_LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    sample, messages = build_sample()
    build_comparison(sample)
    write_outputs(sample, messages)
    print(SAMPLE)
    print(COMPARISON)
    print(WORD_SCALE)
    print(QA_LOG)


if __name__ == "__main__":
    main()
