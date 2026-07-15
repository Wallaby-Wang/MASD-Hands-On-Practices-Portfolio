from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "screenshots"
ANNOTATED = ROOT / "annotated_screenshots"
REVIEW = ROOT / "review_previews"
QA_DIR = ROOT / "qa_logs"
CONTACT_SHEET = QA_DIR / "precision_annotations_contact_sheet.jpg"
QA_LOG = QA_DIR / "precision_annotations_qa.txt"

PANEL_WIDTH = 760
CARD_HEIGHT = 330
CARD_X_INSET = 30
HEADER_ZONE = (1080, 35, 1840, 220)
FOOTER_ZONE = (1110, 2160, 1810, 2370)

RED = "#D93025"
PANEL = "#EAF4FC"
CARD = "#FFFFFF"
CARD_RULE = "#B7D3E8"
WHITE = "#FFFFFF"
INK = "#16364F"
BODY = "#36566F"
MUTED = "#5F7F97"


@dataclass(frozen=True)
class Callout:
    number: str
    title: str
    evidence: str
    mechanism: str
    box: tuple[int, int, int, int]
    badge: tuple[int, int]
    radius: int = 18


@dataclass(frozen=True)
class ScreenSpec:
    file: str
    chapter: str
    subtitle: str
    callouts: tuple[Callout, ...]
    protected: tuple[tuple[str, tuple[int, int, int, int]], ...] = ()


def c(number, title, evidence, mechanism, box, badge, radius=18):
    return Callout(str(number).zfill(2), title, evidence, mechanism, box, badge, radius)


SPECS = (
    ScreenSpec(
        "chapter02_widget_tree_counter_incremented.png",
        "Chapter 2",
        "Widget tree and state",
        (
            c(1, "App structure", "The page title confirms the Scaffold shell.", "MaterialApp / Scaffold", (20, 118, 1060, 278), (1028, 140), 0),
            c(2, "Widget tree", "The screen shows the widget nesting used in code.", "Center / Column / Text", (120, 1010, 960, 1405), (142, 1032)),
            c(3, "Counter state", "Value 2 records two successful button taps.", "setState() / rebuild", (230, 1420, 850, 1545), (875, 1442)),
            c(4, "Tap action", "The plus button updates the stored counter.", "FloatingActionButton", (875, 2120, 1050, 2315), (860, 2100), 28),
        ),
        (
            ("appbar title", (245, 165, 835, 245)),
            ("widget tree text", (140, 1260, 945, 1395)),
            ("counter text", (275, 1440, 810, 1535)),
            ("fab icon", (920, 2170, 1015, 2270)),
        ),
    ),
    ScreenSpec(
        "chapter03_part1_dice_roller_rolled.png",
        "Chapter 3 Part 1",
        "Dice roller interaction",
        (
            c(1, "Gradient screen", "One container styles the full practice area.", "GradientContainer", (18, 110, 1062, 2320), (1036, 136), 0),
            c(2, "Dice asset", "The displayed face comes from the image set.", "Image.asset / state", (310, 1010, 770, 1465), (330, 1032), 30),
            c(3, "Random roll", "A tap generates and displays a new value.", "Random / setState()", (365, 1545, 715, 1680), (738, 1565), 32),
        ),
        (
            ("screen title", (275, 730, 810, 900)),
            ("dice pips", (390, 1075, 700, 1405)),
            ("roll button content", (410, 1570, 670, 1655)),
        ),
    ),
    ScreenSpec(
        "chapter03_part2_restaurant_app_main.png",
        "Chapter 3 Part 2",
        "Restaurant home screen",
        (
            c(1, "Custom app bar", "Centered title and SVG actions.", "AppBar / actions", (20, 122, 1060, 271), (1048, 100), 0),
            c(2, "Search input", "Icon and field share one row.", "Row / Expanded", (44, 338, 1036, 480), (1012, 354), 24),
            c(3, "Category list", "Asset cards scroll horizontally.", "ListView.separated", (44, 646, 974, 977), (998, 665), 20),
            c(4, "Diet card", "Model data builds one complete card.", "DietModel / ListView", (44, 1147, 633, 1871), (657, 1168), 24),
        ),
        (
            ("appbar content", (42, 158, 1050, 260)),
            ("search content", (88, 368, 875, 438)),
            ("category content", (105, 700, 906, 921)),
            ("diet content", (105, 1212, 625, 1863)),
        ),
    ),
    ScreenSpec(
        "chapter04_contact_list_main.png",
        "Chapter 4",
        "Contact list",
        (
            c(1, "Contact route", "The app bar identifies the current screen.", "Scaffold / AppBar", (20, 118, 1060, 276), (1028, 140), 0),
            c(2, "Built contact rows", "Five contacts are generated from one data list.", "ListView.builder", (28, 300, 1052, 1428), (1025, 294), 26),
        ),
        (
            ("appbar title", (380, 170, 700, 245)),
            ("contact rows", (70, 330, 990, 1400)),
        ),
    ),
    ScreenSpec(
        "chapter04_contact_detail.png",
        "Chapter 4",
        "Selected contact detail",
        (
            c(1, "Detail route", "The selected name appears on the new screen.", "Navigator.push", (20, 118, 1060, 276), (1028, 140), 0),
            c(2, "Profile image", "The tapped contact image is passed forward.", "ContactModel / asset", (300, 975, 780, 1440), (322, 997), 230),
            c(3, "Matched details", "Name and phone match the selected row.", "Route data", (292, 1488, 805, 1705), (832, 1510), 20),
        ),
        (
            ("appbar content", (45, 165, 520, 245)),
            ("profile person", (455, 990, 720, 1430)),
            ("identity text", (325, 1500, 765, 1695)),
        ),
    ),
    ScreenSpec(
        "chapter05_food_category_grid_main.png",
        "Chapter 5",
        "Food category grid",
        (
            c(1, "Grid route", "The app bar names the active category view.", "Scaffold / AppBar", (20, 118, 1060, 276), (1028, 140), 0),
            c(2, "Two-column grid", "Six image tiles keep a stable layout.", "GridView.builder", (38, 320, 1042, 1778), (1018, 300), 28),
        ),
        (
            ("appbar title", (320, 170, 760, 245)),
            ("grid tile content", (55, 335, 1025, 1765)),
        ),
    ),
    ScreenSpec(
        "chapter05_food_category_detail.png",
        "Chapter 5",
        "Grid item detail",
        (
            c(1, "Selected route", "The tapped category becomes the page title.", "Navigator.push", (20, 118, 1060, 276), (1028, 140), 0),
            c(2, "Food image", "The selected asset fills the detail header.", "Image.asset", (54, 335, 1026, 1010), (76, 310), 28),
            c(3, "Food details", "Name, rating and description reuse model data.", "Shared model data", (50, 1055, 1030, 1450), (1052, 1078), 20),
        ),
        (
            ("appbar content", (45, 165, 390, 245)),
            ("food image", (62, 345, 1018, 1005)),
            ("detail text", (60, 1070, 1015, 1435)),
        ),
    ),
    ScreenSpec(
        "chapter06_bmi_calculator_result.png",
        "Chapter 6",
        "BMI calculation result",
        (
            c(1, "Input values", "Height and weight remain visible after calculation.", "TextEditingController", (50, 330, 1030, 685), (1028, 310), 18),
            c(2, "Calculate action", "The button evaluates the BMI formula.", "onPressed / formula", (50, 720, 1030, 870), (1028, 700), 70),
            c(3, "Result status", "BMI 22.49 is classified as Normal.", "Conditional display", (50, 935, 1030, 1265), (1028, 915), 38),
        ),
        (
            ("input content", (90, 350, 1000, 670)),
            ("button content", (390, 755, 700, 835)),
            ("result text", (340, 1000, 740, 1205)),
        ),
    ),
    ScreenSpec(
        "chapter07_sqlite_created.png",
        "Chapter 7",
        "SQLite note created",
        (
            c(1, "Saved note", "The stored title and description return as one row.", "SQLite read", (30, 320, 1050, 515), (1025, 300), 28),
            c(2, "New note action", "The floating button opens the editor.", "FloatingActionButton", (875, 2135, 1050, 2315), (858, 2115), 28),
        ),
        (
            ("note content", (75, 350, 970, 480)),
            ("fab content", (920, 2180, 1010, 2275)),
        ),
    ),
    ScreenSpec(
        "chapter07_sqlite_modal.png",
        "Chapter 7",
        "Create note workflow",
        (
            c(1, "Modal editor", "A bottom sheet keeps editing in context.", "showModalBottomSheet", (10, 1835, 1070, 2390), (1035, 1812), 38),
            c(2, "Note fields", "Title and description collect local data.", "TextField controllers", (30, 1910, 1050, 2178), (1025, 1890), 12),
            c(3, "Create action", "The button inserts a new SQLite row.", "INSERT / refresh", (705, 2195, 1050, 2345), (680, 2268), 70),
        ),
        (
            ("field content", (38, 1930, 1040, 2165)),
            ("button content", (740, 2210, 1035, 2325)),
        ),
    ),
    ScreenSpec(
        "chapter09_map_marker_snackbar.png",
        "Chapter 9",
        "KL landmarks on OpenStreetMap",
        (
            c(1, "OSM map", "Map tiles provide the geographic context.", "TileLayer", (16, 278, 1064, 2325), (1038, 300), 0),
            c(2, "KL markers", "Colored markers identify landmark locations.", "MarkerLayer", (175, 1000, 850, 1585), (870, 1022), 24),
            c(3, "Recenter action", "The floating control restores the KL view.", "MapController", (870, 2135, 1045, 2315), (850, 2115), 28),
        ),
        (
            ("map markers", (195, 1030, 830, 1570)),
            ("recenter icon", (915, 2180, 1015, 2280)),
        ),
    ),
    ScreenSpec(
        "chapter09_map_recentered.png",
        "Chapter 9",
        "Recentered landmark view",
        (
            c(1, "Map recentered", "The camera returns to Kuala Lumpur.", "MapController.move()", (16, 278, 1064, 2325), (1038, 300), 0),
            c(2, "Landmark set", "All colored markers remain visible.", "MarkerLayer", (175, 1000, 850, 1585), (870, 1022), 24),
            c(3, "Location action", "The button triggers the camera update.", "FloatingActionButton", (870, 2135, 1045, 2315), (850, 2115), 28),
        ),
        (
            ("map markers", (195, 1030, 830, 1570)),
            ("recenter icon", (915, 2180, 1015, 2280)),
        ),
    ),
)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default()


def intersects(a, b) -> bool:
    return max(a[0], b[0]) < min(a[2], b[2]) and max(a[1], b[1]) < min(a[3], b[3])


def frame_segments(box, width=4):
    x1, y1, x2, y2 = box
    half = width // 2 + 1
    return (
        (x1 - half, y1 - half, x2 + half, y1 + half),
        (x1 - half, y2 - half, x2 + half, y2 + half),
        (x1 - half, y1 - half, x1 + half, y2 + half),
        (x2 - half, y1 - half, x2 + half, y2 + half),
    )


def badge_box(badge, size=48):
    cx, cy = badge
    half = size // 2
    return (cx - half, cy - half, cx + half, cy + half)


def wrap(draw, text, text_font, max_width):
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if not current or draw.textlength(candidate, font=text_font) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def card_positions(count):
    return {
        2: (360, 980),
        3: (300, 760, 1220),
        4: (290, 700, 1110, 1520),
    }[count]


def validate(spec: ScreenSpec, width: int, height: int):
    messages = []
    for item in spec.callouts:
        x1, y1, x2, y2 = item.box
        if not (0 <= x1 < x2 < width and 0 <= y1 < y2 < height):
            raise ValueError(f"{spec.file} {item.number}: frame outside screenshot")
        badge = badge_box(item.badge)
        if not (0 <= badge[0] and badge[2] <= width and 0 <= badge[1] and badge[3] <= height):
            raise ValueError(f"{spec.file} {item.number}: number badge outside screenshot")
        for name, protected in spec.protected:
            if any(intersects(segment, protected) for segment in frame_segments(item.box)):
                raise ValueError(f"{spec.file} {item.number}: frame touches {name}")
            if intersects(badge, protected):
                raise ValueError(f"{spec.file} {item.number}: badge touches {name}")
    messages.append(f"PASS {spec.file}: frames and number badges avoid protected content")

    for i, first in enumerate(spec.callouts):
        for second in spec.callouts[i + 1 :]:
            if any(intersects(a, b) for a in frame_segments(first.box) for b in frame_segments(second.box)):
                raise ValueError(f"{spec.file}: frame borders overlap ({first.number}, {second.number})")
    messages.append(f"PASS {spec.file}: annotation borders do not overlap")
    return messages


def draw_badge(draw, item: Callout):
    box = badge_box(item.badge)
    draw.ellipse(box, fill=RED, outline=WHITE, width=2)
    number_font = font(24, bold=True)
    text_box = draw.textbbox((0, 0), item.number, font=number_font)
    tw, th = text_box[2] - text_box[0], text_box[3] - text_box[1]
    draw.text((item.badge[0] - tw / 2, item.badge[1] - th / 2 - 2), item.number, fill=WHITE, font=number_font)


def draw_card(draw, item: Callout, y: int, panel_x: int):
    x1 = panel_x + CARD_X_INSET
    x2 = panel_x + PANEL_WIDTH - CARD_X_INSET
    y2 = y + CARD_HEIGHT
    draw.rounded_rectangle((x1, y, x2, y2), radius=24, fill=CARD, outline=CARD_RULE, width=3)
    draw.rounded_rectangle((x1, y, x1 + 10, y2), radius=5, fill=RED)

    title_font, body_font, mech_font = font(58, True), font(48), font(42, True)
    draw.text((x1 + 28, y + 24), item.number, fill=RED, font=title_font)
    draw.text((x1 + 112, y + 24), item.title, fill=INK, font=title_font)

    body_lines = wrap(draw, item.evidence, body_font, x2 - x1 - 56)
    body_y = y + 104
    for line in body_lines:
        draw.text((x1 + 28, body_y), line, fill=BODY, font=body_font)
        body_y += 57

    divider_y = y2 - 72
    draw.line((x1 + 28, divider_y, x2 - 28, divider_y), fill=CARD_RULE, width=3)
    draw.text((x1 + 28, y2 - 60), item.mechanism, fill=RED, font=mech_font)
    return (x1, y, x2, y2), body_lines


def validate_cards(draw, spec: ScreenSpec, cards):
    title_font, body_font, mech_font = font(58, True), font(48), font(42, True)
    card_width = PANEL_WIDTH - CARD_X_INSET * 2
    title_width = card_width - 140
    body_width = card_width - 56
    messages = []

    for item, (_, body_lines) in zip(spec.callouts, cards):
        title_px = draw.textlength(item.title, font=title_font)
        mechanism_px = draw.textlength(item.mechanism, font=mech_font)
        if title_px > title_width:
            raise ValueError(f"{spec.file} {item.number}: title overflow ({title_px:.1f}px > {title_width}px)")
        if mechanism_px > body_width:
            raise ValueError(f"{spec.file} {item.number}: mechanism overflow ({mechanism_px:.1f}px > {body_width}px)")
        if len(body_lines) > 2:
            raise ValueError(f"{spec.file} {item.number}: evidence exceeds two lines")
        if any(draw.textlength(line, font=body_font) > body_width for line in body_lines):
            raise ValueError(f"{spec.file} {item.number}: evidence line overflow")
        messages.append(
            f"PASS {spec.file} {item.number}: title {title_px:.0f}px; evidence {len(body_lines)} line(s); mechanism {mechanism_px:.0f}px"
        )

    card_boxes = [card[0] for card in cards]
    for first, second in zip(card_boxes, card_boxes[1:]):
        if intersects(first, second):
            raise ValueError(f"{spec.file}: evidence cards overlap")
    if intersects(HEADER_ZONE, card_boxes[0]):
        raise ValueError(f"{spec.file}: header overlaps first evidence card")
    if intersects(FOOTER_ZONE, card_boxes[-1]):
        raise ValueError(f"{spec.file}: footer overlaps final evidence card")
    messages.append(f"PASS {spec.file}: header, evidence cards and footer do not overlap")
    return messages


def build_one(spec: ScreenSpec):
    source = Image.open(SCREENSHOTS / spec.file).convert("RGB")
    width, height = source.size
    if (width, height) != (1080, 2400):
        raise ValueError(f"Unexpected size for {spec.file}: {width}x{height}")
    messages = validate(spec, width, height)

    panel_x = width
    canvas = Image.new("RGB", (width + PANEL_WIDTH, height), PANEL)
    canvas.paste(source, (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((panel_x, 0, panel_x + 4, height), fill="#9FC5E0")
    draw.text((panel_x + 30, 40), spec.chapter, fill=RED, font=font(44, True))
    draw.text((panel_x + 30, 88), "Evidence", fill=INK, font=font(80, True))
    draw.text((panel_x + 30, 166), spec.subtitle, fill=MUTED, font=font(46))

    cards = []
    for item, card_y in zip(spec.callouts, card_positions(len(spec.callouts))):
        if item.radius:
            draw.rounded_rectangle(item.box, radius=item.radius, outline=RED, width=4)
        else:
            draw.rectangle(item.box, outline=RED, width=4)
        draw_badge(draw, item)
        cards.append(draw_card(draw, item, card_y, panel_x))

    footer = FOOTER_ZONE
    draw.rounded_rectangle(footer, radius=22, fill="#0E2B45", outline=CARD_RULE, width=3)
    draw.text((footer[0] + 28, footer[1] + 30), "Verified on Pixel 7", fill=WHITE, font=font(40, True))
    draw.text((footer[0] + 28, footer[1] + 92), "Flutter UI and supplied assets", fill="#C9DDEA", font=font(36))
    messages.extend(validate_cards(draw, spec, cards))

    if canvas.size != (1840, 2400):
        raise ValueError(f"Unexpected annotated size for {spec.file}: {canvas.size}")

    ANNOTATED.mkdir(parents=True, exist_ok=True)
    output = ANNOTATED / f"{Path(spec.file).stem}_annotated.png"
    canvas.save(output, optimize=True)

    if spec.file == "chapter03_part2_restaurant_app_main.png":
        REVIEW.mkdir(parents=True, exist_ok=True)
        canvas.save(REVIEW / "chapter03_part2_restaurant_precision_v2.png", optimize=True)
    return output, messages


def build_contact_sheet(paths):
    thumb_w, thumb_h = 430, 600
    columns = 3
    rows = (len(paths) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * thumb_w, rows * (thumb_h + 55)), WHITE)
    draw = ImageDraw.Draw(sheet)
    label_font = font(18, True)
    for index, path in enumerate(paths):
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w - 20, thumb_h - 20), Image.Resampling.LANCZOS)
        col, row = index % columns, index // columns
        x = col * thumb_w + (thumb_w - image.width) // 2
        y = row * (thumb_h + 55) + 10
        sheet.paste(image, (x, y))
        draw.text((col * thumb_w + 12, y + thumb_h), path.stem.replace("_annotated", ""), fill="#172033", font=label_font)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    sheet.save(CONTACT_SHEET, quality=92, optimize=True)


def write_log(messages: Iterable[str], count: int):
    lines = [
        "Precision annotation QA",
        f"Annotated screenshots: {count}",
        "Panel style: 760px light-blue sidebar with balanced sentence-case evidence cards",
        "Typography: chapter 44px; title 80px; subtitle 46px; cards 58/48/42px; footer 40/36px",
        "Number badges: matched to right-side cards and checked against protected UI content",
        "",
        *messages,
    ]
    QA_LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    outputs, messages = [], []
    for spec in SPECS:
        output, result = build_one(spec)
        outputs.append(output)
        messages.extend(result)
    build_contact_sheet(outputs)
    write_log(messages, len(outputs))
    print(f"Generated {len(outputs)} precision annotations")
    print(CONTACT_SHEET)
    print(QA_LOG)


if __name__ == "__main__":
    main()
