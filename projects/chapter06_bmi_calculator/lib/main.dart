import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const BmiApp());
}

class MyApp extends BmiApp {
  const MyApp({super.key});
}

class BmiApp extends StatelessWidget {
  const BmiApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: BMICalculator(),
    );
  }
}
