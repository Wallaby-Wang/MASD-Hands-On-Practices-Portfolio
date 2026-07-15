import 'package:flutter/material.dart';
import 'gradient_container.dart';

void main() {
  runApp(const DiceRollerApp());
}

class MyApp extends DiceRollerApp {
  const MyApp({super.key});
}

class DiceRollerApp extends StatelessWidget {
  const DiceRollerApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        body: GradientContainer(
          Color.fromARGB(255, 52, 40, 122),
          Color.fromARGB(255, 114, 80, 196),
        ),
      ),
    );
  }
}
