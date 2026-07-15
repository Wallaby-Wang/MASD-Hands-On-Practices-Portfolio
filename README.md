# Mobile Application System Design and Development

## Hands-On Practices Portfolio

This repository is a lecture-by-lecture record of the practical work completed for the **Mobile Application System Design and Development** course. It contains nine independent Flutter projects, Pixel 7 emulator evidence, annotated implementation screenshots, source traces, and the final Word portfolio.

The repository is organised to make both the finished applications and the learning process easy to review. Each practice can be opened independently, and every runtime claim is linked to visible evidence or a QA record.

## Submission Links

- [Final Word portfolio](MASD_HandsOn_Practices_Portfolio.docx)
- [Flutter projects](projects/)
- [Latest annotated emulator evidence](annotated_screenshots/)
- [Raw emulator screenshots](screenshots/)
- [Selected code evidence](code_evidence/)
- [Verification and QA logs](qa_logs/)

## Lecture-by-Lecture Work

| Lecture | Flutter project | Practical focus | Emulator evidence |
|---|---|---|---|
| Chapter 1 | Course workspace | Flutter/Android readiness, project organisation, and evidence workflow | Readiness and QA records |
| Chapter 2 | [`chapter02_widget_tree_counter`](projects/chapter02_widget_tree_counter/) | Widget hierarchy, `StatefulWidget`, `setState()`, and `FloatingActionButton` | [Counter state](annotated_screenshots/chapter02_widget_tree_counter_incremented_annotated.png) |
| Chapter 3 Part 1 | [`chapter03_part1_dice_roller`](projects/chapter03_part1_dice_roller/) | Gradient composition, custom widgets, assets, random values, and state rebuilds | [Dice roller](annotated_screenshots/chapter03_part1_dice_roller_rolled_annotated.png) |
| Chapter 3 Part 2 | [`chapter03_part2_restaurant_app`](projects/chapter03_part2_restaurant_app/) | AppBar, search input, horizontal lists, supplied assets, and model-driven cards | [Restaurant UI](annotated_screenshots/chapter03_part2_restaurant_app_main_annotated.png) |
| Chapter 4 | [`chapter04_contact_list_navigation`](projects/chapter04_contact_list_navigation/) | `ListView.builder`, contact models, route navigation, and data transfer | [List](annotated_screenshots/chapter04_contact_list_main_annotated.png) / [Detail](annotated_screenshots/chapter04_contact_detail_annotated.png) |
| Chapter 5 | [`chapter05_food_category_grid`](projects/chapter05_food_category_grid/) | `GridView.builder`, reusable tiles, tap handling, and detail navigation | [Grid](annotated_screenshots/chapter05_food_category_grid_main_annotated.png) / [Detail](annotated_screenshots/chapter05_food_category_detail_annotated.png) |
| Chapter 6 | [`chapter06_bmi_calculator`](projects/chapter06_bmi_calculator/) | `TextEditingController`, numeric parsing, BMI calculation, and conditional output | [BMI result](annotated_screenshots/chapter06_bmi_calculator_result_annotated.png) |
| Chapter 7 | [`chapter07_sqlite_notes_crud`](projects/chapter07_sqlite_notes_crud/) | SQLite database setup and create/read/update/delete note operations | [Editor](annotated_screenshots/chapter07_sqlite_modal_annotated.png) / [Saved note](annotated_screenshots/chapter07_sqlite_created_annotated.png) |
| Chapter 8 | [`chapter08_firebase_notes_crud`](projects/chapter08_firebase_notes_crud/) | Firebase initialisation, Firestore streams, and cloud CRUD source | Source and setup evidence only |
| Chapter 9 | [`chapter09_kl_landmark_explorer`](projects/chapter09_kl_landmark_explorer/) | OpenStreetMap tiles, KL markers, user feedback, and `MapController` recentering | [Markers](annotated_screenshots/chapter09_map_marker_snackbar_annotated.png) / [Recentered map](annotated_screenshots/chapter09_map_recentered_annotated.png) |

## Repository Structure

```text
MASD_HandsOn_Submission/
|-- projects/                 # Nine independent Flutter applications
|-- screenshots/              # Original Pixel 7 emulator captures
|-- annotated_screenshots/    # Twelve reviewed evidence images
|-- code_evidence/            # Concise source excerpts by chapter
|-- qa_logs/                  # Analyze, run, image, and document checks
|-- tools/                    # Reproducible report and evidence generators
|-- MASD_HandsOn_Practices_Portfolio.docx
`-- README.md
```

## Running a Practice

Install Flutter and prepare an Android emulator or physical Android device. Then run any chapter independently:

```bash
cd projects/chapter02_widget_tree_counter
flutter pub get
flutter analyze
flutter run
```

Replace the folder name with the chapter you want to inspect. The projects do not depend on one another.

## Visual Evidence Gallery

Each image combines the unmodified emulator screen on the left with concise Flutter evidence on the right. Red frames and numbered badges identify the exact visible controls discussed in the evidence panel.

<table>
  <tr>
    <td><a href="annotated_screenshots/chapter02_widget_tree_counter_incremented_annotated.png"><img src="annotated_screenshots/chapter02_widget_tree_counter_incremented_annotated.png" width="420" alt="Chapter 2 counter evidence"></a></td>
    <td><a href="annotated_screenshots/chapter03_part1_dice_roller_rolled_annotated.png"><img src="annotated_screenshots/chapter03_part1_dice_roller_rolled_annotated.png" width="420" alt="Chapter 3 dice evidence"></a></td>
  </tr>
  <tr>
    <td><a href="annotated_screenshots/chapter03_part2_restaurant_app_main_annotated.png"><img src="annotated_screenshots/chapter03_part2_restaurant_app_main_annotated.png" width="420" alt="Restaurant interface evidence"></a></td>
    <td><a href="annotated_screenshots/chapter04_contact_list_main_annotated.png"><img src="annotated_screenshots/chapter04_contact_list_main_annotated.png" width="420" alt="Contact list evidence"></a></td>
  </tr>
  <tr>
    <td><a href="annotated_screenshots/chapter04_contact_detail_annotated.png"><img src="annotated_screenshots/chapter04_contact_detail_annotated.png" width="420" alt="Contact detail evidence"></a></td>
    <td><a href="annotated_screenshots/chapter05_food_category_grid_main_annotated.png"><img src="annotated_screenshots/chapter05_food_category_grid_main_annotated.png" width="420" alt="Food grid evidence"></a></td>
  </tr>
  <tr>
    <td><a href="annotated_screenshots/chapter05_food_category_detail_annotated.png"><img src="annotated_screenshots/chapter05_food_category_detail_annotated.png" width="420" alt="Food detail evidence"></a></td>
    <td><a href="annotated_screenshots/chapter06_bmi_calculator_result_annotated.png"><img src="annotated_screenshots/chapter06_bmi_calculator_result_annotated.png" width="420" alt="BMI calculation evidence"></a></td>
  </tr>
  <tr>
    <td><a href="annotated_screenshots/chapter07_sqlite_modal_annotated.png"><img src="annotated_screenshots/chapter07_sqlite_modal_annotated.png" width="420" alt="SQLite editor evidence"></a></td>
    <td><a href="annotated_screenshots/chapter07_sqlite_created_annotated.png"><img src="annotated_screenshots/chapter07_sqlite_created_annotated.png" width="420" alt="SQLite saved note evidence"></a></td>
  </tr>
  <tr>
    <td><a href="annotated_screenshots/chapter09_map_marker_snackbar_annotated.png"><img src="annotated_screenshots/chapter09_map_marker_snackbar_annotated.png" width="420" alt="KL map marker evidence"></a></td>
    <td><a href="annotated_screenshots/chapter09_map_recentered_annotated.png"><img src="annotated_screenshots/chapter09_map_recentered_annotated.png" width="420" alt="KL map recenter evidence"></a></td>
  </tr>
</table>

## Verification Summary

- **9/9 Flutter projects** resolved dependencies and passed `flutter analyze` in the recorded verification workflow.
- **12 annotated emulator images** document visible widget composition and interaction results.
- Runnable projects were exercised using the prepared Pixel 7 Android emulator evidence.
- The final portfolio and its generation tools are included so the written submission remains traceable to the source material.

## Firebase Configuration Boundary

Chapter 8 contains the Firestore application source, including Firebase initialisation, realtime reads, and add/update/delete actions. A live cloud run requires a real Firebase project configuration:

1. Register Android package `com.example.chapter08_firebase_notes_crud` in Firebase.
2. Place the resulting `google-services.json` in `projects/chapter08_firebase_notes_crud/android/app/`.
3. Rebuild and run the application.

No Firebase runtime screenshot is claimed without that project-specific file. This boundary is documented deliberately so that the evidence remains accurate and reproducible.

## Notes for Reviewers

- Generated build directories and machine-specific Android/IDE files are excluded from version control.
- Original screenshots are preserved separately from annotated evidence.
- The report focuses on concrete implementation decisions and short reflections rather than long theoretical discussion.
