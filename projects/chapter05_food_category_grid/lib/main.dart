import 'package:flutter/material.dart';
import 'screens/menu_page.dart';

void main() {
  runApp(const FoodCategoryApp());
}

class MyApp extends FoodCategoryApp {
  const MyApp({super.key});
}

class FoodCategoryApp extends StatelessWidget {
  const FoodCategoryApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: MenuPage(),
    );
  }
}
