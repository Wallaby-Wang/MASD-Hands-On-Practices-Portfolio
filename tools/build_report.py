from __future__ import annotations

from datetime import date
from hashlib import sha256
from pathlib import Path
import os
import zipfile

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"
ANNOTATED = ROOT / "annotated_screenshots"
QA_DIR = ROOT / "qa_logs"
OUT = Path(os.environ.get("MASD_REPORT_OUT", ROOT / "MASD_HandsOn_Practices_Portfolio.docx"))

GREEN = "70AD47"
PALE_GREEN = "F1FAF8"
LIGHT_GREEN = "E2F0D9"
WHITE = "FFFFFF"
BLACK = "000000"
GRID = "7F7F7F"
MUTED = RGBColor(89, 89, 89)


def set_run_font(run, size=12, bold=None, italic=None, color=BLACK, name="Times New Roman"):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color) if isinstance(color, str) else color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        r_fonts.set(qn(f"w:{key}"), name)


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=90, bottom=90, end=90):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.find(qn("w:tcMar"))
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for name, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{name}"))
        if node is None:
            node = OxmlElement(f"w:{name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_cell_width(cell, width):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width))
    tc_w.set(qn("w:type"), "dxa")


def set_table_borders(table, color=GRID, size="6"):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = borders.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), "single" if size != "0" else "nil")
        node.set(qn("w:sz"), size)
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)


def set_table_layout(table, widths, total_width=9740, borders=True):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    tbl_pr = table._tbl.tblPr

    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(total_width))
    tbl_w.set(qn("w:type"), "dxa")

    layout = tbl_pr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tbl_pr.append(layout)
    layout.set(qn("w:type"), "fixed")

    grid_cols = list(table._tbl.tblGrid.gridCol_lst)
    for index, width in enumerate(widths):
        if index < len(grid_cols):
            grid_cols[index].set(qn("w:w"), str(width))

    for row in table.rows:
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn("w:cantSplit")) is None:
            tr_pr.append(OxmlElement("w:cantSplit"))
        for index, cell in enumerate(row.cells):
            set_cell_width(cell, widths[index])
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

    set_table_borders(table, size="6" if borders else "0")


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    header = tr_pr.find(qn("w:tblHeader"))
    if header is None:
        header = OxmlElement("w:tblHeader")
        tr_pr.append(header)
    header.set(qn("w:val"), "true")


def style_table_paragraph(paragraph, size=10.5, bold=False, color=BLACK, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    paragraph.alignment = align
    paragraph.paragraph_format.line_spacing = 1.25
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    for run in paragraph.runs:
        set_run_font(run, size=size, bold=bold, color=color)


def academic_table(doc, headers, rows, widths, alignments=None, font_size=10.5):
    table = doc.add_table(rows=1, cols=len(headers))
    set_table_layout(table, widths)
    repeat_header(table.rows[0])

    for index, (cell, header) in enumerate(zip(table.rows[0].cells, headers)):
        shade_cell(cell, GREEN)
        paragraph = cell.paragraphs[0]
        paragraph.add_run(header)
        style_table_paragraph(paragraph, size=10.5, bold=True, color=WHITE, align=WD_ALIGN_PARAGRAPH.CENTER)

    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for column_index, (cell, value) in enumerate(zip(cells, values)):
            if row_index % 2 == 0:
                shade_cell(cell, PALE_GREEN)
            paragraph = cell.paragraphs[0]
            paragraph.add_run(value)
            alignment = alignments[column_index] if alignments else WD_ALIGN_PARAGRAPH.JUSTIFY
            style_table_paragraph(paragraph, size=font_size, align=alignment)
    return table


def configure_styles(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.header_distance = Inches(0.51)
    section.footer_distance = Inches(0.49)
    section.different_first_page_header_footer = True

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)

    heading_1 = doc.styles["Heading 1"]
    heading_1.font.name = "Times New Roman"
    heading_1.font.size = Pt(14)
    heading_1.font.bold = True
    heading_1.font.color.rgb = RGBColor(0, 0, 0)
    heading_1.paragraph_format.line_spacing = 1.5
    heading_1.paragraph_format.space_before = Pt(8)
    heading_1.paragraph_format.space_after = Pt(6)
    heading_1.paragraph_format.keep_with_next = True

    heading_2 = doc.styles["Heading 2"]
    heading_2.font.name = "Times New Roman"
    heading_2.font.size = Pt(12)
    heading_2.font.bold = True
    heading_2.font.color.rgb = RGBColor(0, 0, 0)
    heading_2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    heading_2.paragraph_format.line_spacing = 1.5
    heading_2.paragraph_format.space_before = Pt(8.85)
    heading_2.paragraph_format.space_after = Pt(4)
    heading_2.paragraph_format.keep_with_next = True

    caption = doc.styles["Caption"]
    caption.font.name = "Times New Roman"
    caption.font.size = Pt(10)
    caption.font.color.rgb = RGBColor(0, 0, 0)
    caption.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.paragraph_format.line_spacing = 1.5
    caption.paragraph_format.space_before = Pt(2)
    caption.paragraph_format.space_after = Pt(6)

    settings = doc.settings._element
    update = settings.find(qn("w:updateFields"))
    if update is None:
        update = OxmlElement("w:updateFields")
        settings.append(update)
    update.set(qn("w:val"), "true")

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " PAGE "
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend((begin, instruction, end))
    set_run_font(run, size=10)


def add_body_paragraph(doc, text, lead=None, after=6):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(after)
    if lead:
        run = paragraph.add_run(lead)
        set_run_font(run, bold=True)
    run = paragraph.add_run(text)
    set_run_font(run)
    return paragraph


def add_cover(doc):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(110)
    run = paragraph.add_run("MOBILE APPLICATION SYSTEM DESIGN AND DEVELOPMENT")
    set_run_font(run, size=14, bold=True)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(24)
    paragraph.paragraph_format.space_after = Pt(8)
    run = paragraph.add_run("Hands-On Practices Portfolio")
    set_run_font(run, size=24, bold=True)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("A structured record of Flutter implementation, emulator evidence, and practical learning")
    set_run_font(run, size=12, italic=True, color=MUTED)

    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(48)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("Course Practice Submission")
    set_run_font(run, size=12, bold=True)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(date.today().strftime("%d %B %Y"))
    set_run_font(run, size=12)

    doc.add_page_break()


def add_toc(doc):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(18)
    run = paragraph.add_run("Table of Contents")
    set_run_font(run, size=14, bold=True)

    paragraph = doc.add_paragraph()
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = ' TOC \\o "1-2" \\h \\z \\u '
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "The table of contents will update automatically in Microsoft Word."
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend((begin, instruction, separate, placeholder, end))
    set_run_font(run, size=12)
    doc.add_page_break()


modules = [
    {
        "title": "Chapter 1 - Course Readiness and Mobile Application Context",
        "project": "Course workspace and nine Flutter practice projects",
        "objective": "Establish a reliable Flutter and Android workflow before moving into widget composition, interaction, storage, cloud services, and maps.",
        "records": [
            ("Development readiness", "Organised nine independent Flutter projects under one submission folder.", "A consistent project structure made every later practice independently runnable and reviewable."),
            ("Toolchain verification", "Resolved dependencies and completed static analysis for all projects.", "flutter pub get and flutter analyze provided repeatable evidence instead of relying only on screenshots."),
            ("Evidence discipline", "Kept emulator captures, code evidence, QA logs, and report assets in separate folders.", "The folder structure records both the result and the process used to verify it."),
        ],
        "traces": [
            ("projects/", "Nine isolated Flutter applications", "Keeps each lecture practice self-contained."),
            ("screenshots/", "Raw Pixel 7 emulator captures", "Preserves unedited runtime evidence."),
            ("qa_logs/", "Analyze and document QA records", "Provides a checkable learning trail."),
        ],
        "images": [],
        "reflection": "I treated setup as part of the learning process rather than as an invisible preliminary step. Keeping each lecture in its own project made it easier to compare widget, state, navigation, and storage patterns without mixing unrelated code. It also gave me a clear way to prove that every practice had been completed and checked.",
    },
    {
        "title": "Chapter 2 - Widget Tree and Stateful Counter",
        "project": "chapter02_widget_tree_counter",
        "objective": "Translate a visible interface into a Flutter widget hierarchy and verify how setState() rebuilds the affected screen.",
        "records": [
            ("Widget hierarchy", "Built the page with MaterialApp, Scaffold, AppBar, Center, Column, Text, and FloatingActionButton.", "The emulator displays both the widget-tree description and its rendered result."),
            ("State update", "Stored the counter in State and updated it through setState().", "The annotated value 2 records two successful interactions and rebuilds."),
            ("Interaction control", "Connected the floating action button to the increment method.", "The action separates the user event from the visible counter widget."),
        ],
        "traces": [
            ("lib/main.dart", "StatefulWidget and State", "Owns the changing counter value."),
            ("lib/main.dart", "setState()", "Triggers a rebuild after each tap."),
            ("lib/main.dart", "FloatingActionButton", "Provides the event that changes state."),
        ],
        "images": [
            ("chapter02_widget_tree_counter_incremented_annotated.png", "Figure 2.1. Widget hierarchy and counter state after interaction.", "The app structure, visible widget tree, updated value, and tap control are identified in one runtime capture."),
        ],
        "reflection": "This practice made the relationship between code nesting and screen layout much more concrete. The counter also showed that setState() does not replace the whole application; it asks Flutter to rebuild the relevant widget state. Capturing the value after two taps gave me a simple but visible interaction check.",
    },
    {
        "title": "Chapter 3 Part 1 - Gradient and Dice Roller Interaction",
        "project": "chapter03_part1_dice_roller",
        "objective": "Combine custom widgets, image assets, styling, and random state updates in one interactive screen.",
        "records": [
            ("Reusable styling", "Separated the gradient background and styled text into dedicated widgets.", "The screen remains readable while layout responsibilities stay outside the dice logic."),
            ("Asset pipeline", "Loaded dice faces with Image.asset according to the current state value.", "The annotated dice face confirms that the supplied assets are rendered correctly."),
            ("Random interaction", "Generated a value from 1 to 6 and rebuilt the displayed image after a tap.", "Random.nextInt and setState() connect the button event to visible feedback."),
        ],
        "traces": [
            ("lib/gradient_container.dart", "LinearGradient and reusable child", "Defines the full-screen visual container."),
            ("lib/dice_roller.dart", "Random and setState()", "Changes the selected dice asset."),
            ("lib/styled_text.dart", "Custom StatelessWidget", "Keeps text styling reusable."),
        ],
        "images": [
            ("chapter03_part1_dice_roller_rolled_annotated.png", "Figure 3.1. Gradient layout, dice asset, and random roll evidence.", "The runtime image connects the visual container, selected asset, and state-changing action."),
        ],
        "reflection": "The useful lesson was not only how to generate a random number, but how to divide a small screen into focused widgets. Moving the gradient and text styling out of the stateful dice widget made the rebuild logic easier to understand. I also learned to verify that asset names and pubspec declarations match the state values used in code.",
    },
    {
        "title": "Chapter 3 Part 2 - Restaurant Application Interface",
        "project": "chapter03_part2_restaurant_app",
        "objective": "Compose a richer mobile home screen from navigation actions, editable input, horizontal lists, models, and supplied visual assets.",
        "records": [
            ("Page composition", "Created a custom AppBar, search field, category section, and recommendation section.", "The annotated screen separates the four main layout regions."),
            ("Horizontal browsing", "Used ListView.separated with Axis.horizontal for category and diet content.", "Stable card spacing makes the lists scannable without changing the page height."),
            ("Model-driven cards", "Mapped CategoryModel and DietModel data into reusable visual cards.", "Images, labels, metadata, and actions are populated from structured data."),
        ],
        "traces": [
            ("lib/homepage.dart", "AppBar, TextField, and ListView.separated", "Composes the complete restaurant home screen."),
            ("lib/models/category.dart", "CategoryModel", "Stores category labels, icons, and colours."),
            ("lib/models/diet.dart", "DietModel", "Supplies recommendation card content."),
        ],
        "images": [
            ("chapter03_part2_restaurant_app_main_annotated.png", "Figure 3.2. Restaurant home screen and its principal Flutter sections.", "The callouts show how navigation, search, horizontal categories, and reusable diet cards form one coherent page."),
        ],
        "reflection": "This practice pushed me beyond making widgets merely appear on screen. I had to pay attention to spacing, hierarchy, card consistency, and the way partially visible horizontal content suggests scrolling. Using models also made it clear why UI code becomes easier to maintain when content is separated from presentation.",
    },
    {
        "title": "Chapter 4 - Contact List and Navigation",
        "project": "chapter04_contact_list_navigation",
        "objective": "Build a data-driven contact list and pass the selected contact to a separate detail route.",
        "records": [
            ("Dynamic list", "Generated five contact rows with ListView.builder.", "Every row reuses the same structure while reading a different ContactModel."),
            ("Route navigation", "Opened DetailsPage with Navigator.push when a row was tapped.", "The second capture proves that the application reached a new route."),
            ("Data transfer", "Passed the selected name, phone number, and image to the destination screen.", "The detail values match the first contact shown in the source list."),
        ],
        "traces": [
            ("lib/homepage.dart", "ListView.builder and onTap", "Builds rows and initiates navigation."),
            ("lib/detailspage.dart", "DetailsPage constructor", "Receives and displays the selected contact."),
            ("lib/models/contact.dart", "ContactModel", "Keeps contact fields together."),
        ],
        "images": [
            ("chapter04_contact_list_main_annotated.png", "Figure 4.1. Model-driven contact list.", "Five reusable rows demonstrate list construction from shared data."),
            ("chapter04_contact_detail_annotated.png", "Figure 4.2. Detail route after selecting Aina Hassan.", "The destination confirms navigation and matching route data."),
        ],
        "reflection": "Seeing the source list and destination screen together helped me understand the route stack more clearly. The important part was not just calling Navigator.push, but sending the correct model data and proving that the destination matched the tapped row. This pattern is reusable for many master-detail mobile interfaces.",
    },
    {
        "title": "Chapter 5 - Food Category Grid and Detail Extension",
        "project": "chapter05_food_category_grid",
        "objective": "Arrange asset-backed categories in a stable grid and extend the practice with a tappable detail page.",
        "records": [
            ("Grid layout", "Rendered six food categories in two columns with GridView.builder.", "The annotated grid shows consistent tile dimensions and spacing."),
            ("Reusable tile", "Created CategoryGridItem to present each image and label.", "One widget definition is reused for every category model."),
            ("Detail extension", "Opened a detail page containing the selected image, name, rating, and description.", "The second capture proves that the grid supports a complete interaction flow."),
        ],
        "traces": [
            ("lib/screens/menu_page.dart", "GridView.builder", "Controls the two-column category layout."),
            ("lib/widgets/category_grid_item.dart", "Reusable InkWell tile", "Displays a category and handles taps."),
            ("lib/screens/details_page.dart", "Selected Category model", "Builds the extended detail view."),
        ],
        "images": [
            ("chapter05_food_category_grid_main_annotated.png", "Figure 5.1. Two-column food category grid.", "The complete grid demonstrates repeatable sizing and asset-backed tiles."),
            ("chapter05_food_category_detail_annotated.png", "Figure 5.2. Selected Italian category detail page.", "The image, title, rating, and description extend the classroom grid into a navigable flow."),
        ],
        "reflection": "The grid required more layout discipline than a simple vertical list because every tile had to remain visually consistent. Adding the detail page was a useful extension: it forced me to reuse the selected model instead of rebuilding the same data manually. This made the practice feel like a small but complete application flow.",
    },
    {
        "title": "Chapter 6 - BMI Calculator",
        "project": "chapter06_bmi_calculator",
        "objective": "Read numeric TextField values, perform a BMI calculation, and display a conditional interpretation of the result.",
        "records": [
            ("Controlled input", "Used TextEditingController for height and weight fields.", "The entered values remain visible after calculation and can be read programmatically."),
            ("Numeric calculation", "Parsed the inputs and calculated weight divided by height squared.", "The displayed result of 22.49 provides a worked verification case."),
            ("Conditional feedback", "Classified the result and displayed Normal for the worked values.", "Conditional logic converts a number into user-facing information."),
        ],
        "traces": [
            ("lib/homepage.dart", "TextEditingController", "Reads and preserves both numeric inputs."),
            ("lib/homepage.dart", "calculateBmi()", "Parses values and applies the BMI formula."),
            ("lib/homepage.dart", "Conditional result text", "Maps the calculated value to a status."),
        ],
        "images": [
            ("chapter06_bmi_calculator_result_annotated.png", "Figure 6.1. BMI inputs, calculation action, and conditional result.", "The screenshot keeps the worked input and output visible together so the formula can be checked."),
        ],
        "reflection": "This exercise connected form input to application logic. I learned to treat controller text as untrusted input that must be parsed before calculation, and then to keep the numeric result separate from its descriptive category. Using a visible worked example made the behavior easier to verify than an empty form.",
    },
    {
        "title": "Chapter 7 - SQLite Notes CRUD",
        "project": "chapter07_sqlite_notes_crud",
        "objective": "Connect a Flutter notes interface to persistent local storage with create, read, update, and delete operations.",
        "records": [
            ("Database setup", "Created a notes table and asynchronous helper methods with sqflite.", "The database service separates SQL operations from widget code."),
            ("Create and read", "Collected note data in a bottom sheet, inserted it, and refreshed the list.", "The paired captures show the editor followed by the persisted note."),
            ("Update and delete", "Connected edit and delete controls to the matching database row.", "CRUD methods update storage first and then refresh visible state."),
        ],
        "traces": [
            ("lib/db_service.dart", "openDatabase and notes table", "Initialises persistent local storage."),
            ("lib/db_service.dart", "insert, query, update, and delete", "Implements all four CRUD operations."),
            ("lib/homepage.dart", "showModalBottomSheet and setState()", "Collects input and refreshes the notes list."),
        ],
        "images": [
            ("chapter07_sqlite_modal_annotated.png", "Figure 7.1. Bottom-sheet note editor and create action.", "The modal keeps data entry in context and exposes the fields used for insertion."),
            ("chapter07_sqlite_created_annotated.png", "Figure 7.2. Note returned from SQLite after creation.", "The saved row and its controls provide visible persistence and follow-up CRUD actions."),
        ],
        "reflection": "This was the point where application state stopped being only an in-memory variable. I had to await database operations, refresh the visible list at the correct time, and keep SQL details outside the page widget. Comparing the editor and the returned row made the persistence cycle much easier to understand.",
    },
    {
        "title": "Chapter 8 - Firebase Firestore Notes CRUD",
        "project": "chapter08_firebase_notes_crud",
        "objective": "Prepare a Firestore-backed notes application while clearly separating implemented source code from project-specific cloud configuration.",
        "records": [
            ("Firebase initialisation", "Added Firebase.initializeApp() before running the application.", "The source follows the required asynchronous startup sequence."),
            ("Realtime notes", "Used Cloud Firestore streams and StreamBuilder to display collection changes.", "The UI is structured to react to remote document updates."),
            ("Cloud CRUD", "Implemented add, update, and delete actions for note documents.", "The operations target the notes collection through documented Firestore APIs."),
        ],
        "traces": [
            ("lib/main.dart", "Firebase.initializeApp()", "Initialises Firebase before widget startup."),
            ("lib/main.dart", "StreamBuilder<QuerySnapshot>", "Listens for realtime note changes."),
            ("lib/main.dart", "add, update, and delete", "Implements Firestore document CRUD."),
        ],
        "images": [],
        "boundary": [
            ("Implemented", "Firebase and Firestore source code, Gradle/package preparation, realtime reads, and CRUD actions."),
            ("Required configuration", "Register package com.example.chapter08_firebase_notes_crud and place google-services.json in android/app/."),
            ("Evidence boundary", "No live Firestore screenshot is claimed because a real project-specific google-services.json was not supplied."),
        ],
        "reflection": "The main lesson was that cloud code and cloud configuration are related but not interchangeable. I completed the application-side Firestore flow, but a genuine runtime claim requires credentials from a real Firebase project. Recording that boundary is more accurate than presenting a screenshot that cannot be reproduced.",
    },
    {
        "title": "Chapter 9 - Kuala Lumpur Landmark Explorer",
        "project": "chapter09_kl_landmark_explorer",
        "objective": "Combine OpenStreetMap tiles, Kuala Lumpur coordinates, interactive markers, feedback, and camera control in one map interface.",
        "records": [
            ("Map foundation", "Loaded OpenStreetMap tiles with flutter_map.", "The full geographic context is visible in both emulator captures."),
            ("Landmark markers", "Placed coloured markers at selected Kuala Lumpur coordinates.", "MarkerLayer keeps multiple locations visible and distinguishable."),
            ("Map interaction", "Added marker feedback and a recenter button controlled by MapController.", "The paired views record marker availability and camera restoration."),
        ],
        "traces": [
            ("lib/homepage.dart", "FlutterMap and TileLayer", "Displays the OpenStreetMap base map."),
            ("lib/homepage.dart", "MarkerLayer and landmark data", "Maps coordinates to coloured interactive markers."),
            ("lib/homepage.dart", "MapController.move()", "Returns the camera to the Kuala Lumpur view."),
        ],
        "images": [
            ("chapter09_map_marker_snackbar_annotated.png", "Figure 9.1. OpenStreetMap tiles and Kuala Lumpur landmark markers.", "The map layer and coloured landmark set provide visible location evidence."),
            ("chapter09_map_recentered_annotated.png", "Figure 9.2. Recentered landmark view and camera control.", "The recenter control demonstrates a deliberate MapController interaction."),
        ],
        "reflection": "The map practice connected Flutter widgets to real coordinates rather than only local layout values. I learned that the tile layer, marker layer, and controller have separate responsibilities, and that map interactions need visible feedback just like form or navigation actions. The recenter function also provided a clear way to verify controller-driven camera movement.",
    },
]


def add_overview(doc):
    doc.add_heading("Portfolio Overview", level=1)
    add_body_paragraph(
        doc,
        "This portfolio records the practical work completed across the course. Each module connects a lecture focus to an implemented Flutter project, emulator or source evidence, and a concise learning reflection. The emphasis is on traceable work rather than long theoretical discussion.",
    )
    doc.add_heading("Evidence Map", level=2)
    rows = []
    outcomes = [
        "Workspace, project organisation, and verification workflow",
        "Widget hierarchy and state rebuild",
        "Assets, custom widgets, and random state",
        "Complex UI composition and model-driven lists",
        "List construction, routing, and data transfer",
        "Grid layout and reusable detail navigation",
        "Controlled input, calculation, and conditions",
        "Persistent local CRUD with SQLite",
        "Firestore source and honest configuration boundary",
        "Map tiles, markers, feedback, and camera control",
    ]
    for module, outcome in zip(modules, outcomes):
        runtime = "Source + setup" if "Firebase" in module["title"] else ("Readiness evidence" if not module["images"] else "Pixel 7 emulator")
        rows.append((module["title"].split(" - ")[0], module["project"], runtime, outcome))
    academic_table(
        doc,
        ("Lecture", "Practice project", "Primary evidence", "Learning outcome"),
        rows,
        (1250, 2800, 1800, 3890),
        (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY),
        font_size=10,
    )
    doc.add_heading("Evidence Principles", level=2)
    add_body_paragraph(
        doc,
        "The annotated images are based on actual Pixel 7 emulator captures. The red frames identify visible controls without covering the interface, while the evidence sidebars connect each region to its Flutter mechanism. Chapter 8 is intentionally documented through source and setup evidence because real Firestore execution requires a project-specific configuration file.",
    )


def add_image_evidence(doc, module):
    images = module["images"]
    if not images:
        return

    doc.add_page_break()
    doc.add_heading("Emulator Evidence", level=2)

    if len(images) == 1:
        filename, caption, _ = images[0]
        path = ANNOTATED / filename
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run()
        run.add_picture(str(path), width=Inches(4.75))
        cap = doc.add_paragraph(caption, style="Caption")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        table = doc.add_table(rows=2, cols=2)
        set_table_layout(table, (4870, 4870), borders=False)
        for column, (filename, caption, _) in enumerate(images):
            image_cell = table.rows[0].cells[column]
            caption_cell = table.rows[1].cells[column]
            for cell in (image_cell, caption_cell):
                set_cell_margins(cell, top=20, start=35, bottom=20, end=35)
            image_p = image_cell.paragraphs[0]
            image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            image_p.add_run().add_picture(str(ANNOTATED / filename), width=Inches(3.22))
            caption_p = caption_cell.paragraphs[0]
            caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption_p.add_run(caption)
            style_table_paragraph(caption_p, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.add_heading("Evidence Interpretation", level=2)
    rows = [(item[1].split(".", 1)[0] + ".", item[2]) for item in images]
    academic_table(
        doc,
        ("Figure", "Visible practice evidence"),
        rows,
        (1450, 8290),
        (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY),
        font_size=10.5,
    )


def add_module(doc, module, first=False):
    if not first:
        doc.add_page_break()
    doc.add_heading(module["title"], level=1)
    add_body_paragraph(doc, module["objective"], lead="Practice objective. ")

    doc.add_heading("Hands-On Practice Record", level=2)
    academic_table(
        doc,
        ("Lecture focus", "Completed work", "Flutter mechanism and evidence"),
        module["records"],
        (2050, 3740, 3950),
        (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.JUSTIFY),
    )

    doc.add_heading("Implementation Trace", level=2)
    academic_table(
        doc,
        ("File or area", "Key mechanism", "Practical role"),
        module["traces"],
        (2600, 3100, 4040),
        (WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY),
    )

    if module.get("boundary"):
        doc.add_heading("Firebase Configuration Boundary", level=2)
        academic_table(
            doc,
            ("Status", "Documented evidence"),
            module["boundary"],
            (2300, 7440),
            (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY),
        )

    add_image_evidence(doc, module)
    doc.add_heading("Learning Reflection", level=2)
    add_body_paragraph(doc, module["reflection"], after=0)


def add_final_verification(doc):
    doc.add_page_break()
    doc.add_heading("Final Verification", level=1)
    add_body_paragraph(
        doc,
        "The checks below summarise the evidence prepared for submission and distinguish completed runtime work from configuration-dependent cloud work.",
    )
    academic_table(
        doc,
        ("Verification item", "Result", "Evidence basis"),
        [
            ("Flutter projects", "9 projects organised", "One independent project for each required implementation area."),
            ("Static analysis", "9/9 passed", "Recorded flutter analyze results for every project."),
            ("Annotated runtime images", "12 images", "Pixel 7 emulator captures with precise visual callouts."),
            ("Local interaction", "Verified", "Counter, dice, navigation, grid detail, BMI, SQLite, and map interactions are represented."),
            ("Firebase", "Source + setup only", "No cloud runtime claim without a real google-services.json file."),
            ("Document QA", "Required before replacement", "DOCX export, page rendering, and full visual inspection."),
        ],
        (2300, 1900, 5540),
        (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY),
    )
    doc.add_heading("Submission Contents", level=2)
    add_body_paragraph(
        doc,
        "The submission folder contains this portfolio, the nine Flutter projects, raw emulator captures, the twelve annotated evidence images, selected code evidence, and QA logs. Together, these materials show both the completed applications and the process used to verify them.",
    )


def source_image_hashes():
    hashes = {}
    for module in modules:
        for filename, _, _ in module["images"]:
            path = ANNOTATED / filename
            if not path.exists():
                raise FileNotFoundError(path)
            hashes[filename] = sha256(path.read_bytes()).hexdigest()
    return hashes


def validate_docx(path, expected_hashes):
    document = Document(path)
    if len(document.inline_shapes) != 12:
        raise ValueError(f"Expected 12 inline images, found {len(document.inline_shapes)}")

    section = document.sections[0]
    checks = {
        "page_width": abs(section.page_width.inches - 8.27) < 0.02,
        "page_height": abs(section.page_height.inches - 11.69) < 0.02,
        "left_margin": abs(section.left_margin.inches - 0.75) < 0.02,
        "right_margin": abs(section.right_margin.inches - 0.75) < 0.02,
        "normal_font": document.styles["Normal"].font.name == "Times New Roman",
        "normal_size": document.styles["Normal"].font.size.pt == 12,
        "normal_spacing": document.styles["Normal"].paragraph_format.line_spacing == 1.5,
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError("DOCX style validation failed: " + ", ".join(failed))

    with zipfile.ZipFile(path) as archive:
        media_hashes = {
            sha256(archive.read(name)).hexdigest()
            for name in archive.namelist()
            if name.startswith("word/media/")
        }
    missing = [name for name, digest in expected_hashes.items() if digest not in media_hashes]
    if missing:
        raise ValueError("Latest annotated images missing from DOCX: " + ", ".join(missing))

    return len(document.paragraphs), len(document.tables), len(document.inline_shapes)


def build():
    expected_hashes = source_image_hashes()
    OUT.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    configure_styles(doc)
    add_cover(doc)
    add_toc(doc)
    add_overview(doc)
    for module in modules:
        add_module(doc, module)
    add_final_verification(doc)
    doc.save(OUT)

    paragraphs, tables, images = validate_docx(OUT, expected_hashes)
    print(OUT)
    print(f"Validated: {paragraphs} paragraphs, {tables} tables, {images} latest annotated images")


if __name__ == "__main__":
    build()
