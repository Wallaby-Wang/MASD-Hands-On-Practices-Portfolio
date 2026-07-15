import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const RestaurantApp());
}

class MyApp extends RestaurantApp {
  const MyApp({super.key});
}

class RestaurantApp extends StatelessWidget {
  const RestaurantApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: HomePage(),
    );
  }
}
