import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const ContactApp());
}

class MyApp extends ContactApp {
  const MyApp({super.key});
}

class ContactApp extends StatelessWidget {
  const ContactApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: HomePage(),
    );
  }
}
