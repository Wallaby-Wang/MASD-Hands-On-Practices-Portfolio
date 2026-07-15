# Chapter 8 Firebase Notes CRUD Setup Notes

This project contains the complete Flutter source code for the Firestore CRUD practice.

Live Android execution requires a real Firebase project configuration:

1. Create a Firebase project in Firebase Console.
2. Register the Android app with package name `com.example.chapter08_firebase_notes_crud`.
3. Download `google-services.json`.
4. Place it in `android/app/google-services.json`.
5. Add the Google services plugin in Gradle:
   - project level: `id("com.google.gms.google-services") version "4.4.2" apply false`
   - app level: `id("com.google.gms.google-services")`
6. Set `minSdk = 23`.
7. Create a Firestore database in test mode for class practice.

Because no real `google-services.json` was supplied in the course folder, this submission does not include fake Firebase runtime screenshots.
