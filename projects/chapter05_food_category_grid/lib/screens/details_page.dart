import 'package:flutter/material.dart';
import '../models/category.dart';

class DetailsPage extends StatelessWidget {
  const DetailsPage({super.key, required this.category});

  final Category category;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(category.title, style: const TextStyle(color: Colors.white)),
        backgroundColor: category.color,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            ClipRRect(
              borderRadius: BorderRadius.circular(14),
              child: Image.asset(category.imagePath, width: double.infinity, height: 250, fit: BoxFit.cover),
            ),
            const SizedBox(height: 22),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(category.foodName, style: const TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
                Row(children: [const Icon(Icons.star, color: Colors.amber), const SizedBox(width: 4), Text(category.rating.toString(), style: const TextStyle(fontSize: 20))]),
              ],
            ),
            const SizedBox(height: 20),
            const Text('Description', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w600)),
            const SizedBox(height: 10),
            Text(category.description, style: const TextStyle(fontSize: 16, height: 1.4), textAlign: TextAlign.justify),
          ],
        ),
      ),
    );
  }
}
