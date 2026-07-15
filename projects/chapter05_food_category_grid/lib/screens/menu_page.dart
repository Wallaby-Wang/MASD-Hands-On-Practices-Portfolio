import 'package:flutter/material.dart';
import '../models/category.dart';
import '../widgets/category_grid_item.dart';
import 'details_page.dart';

class MenuPage extends StatelessWidget {
  const MenuPage({super.key});

  @override
  Widget build(BuildContext context) {
    final categories = Category.getAllCategories();
    return Scaffold(
      appBar: AppBar(
        title: const Text('Food Categories', style: TextStyle(color: Colors.white)),
        backgroundColor: Colors.blueAccent,
        centerTitle: true,
      ),
      body: GridView(
        padding: const EdgeInsets.all(18),
        gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
          crossAxisCount: 2,
          childAspectRatio: 1.05,
          crossAxisSpacing: 18,
          mainAxisSpacing: 18,
        ),
        children: [
          for (final category in categories)
            CategoryGridItem(
              category: category,
              onSelectCategory: () {
                Navigator.of(context).push(
                  MaterialPageRoute(builder: (context) => DetailsPage(category: category)),
                );
              },
            ),
        ],
      ),
    );
  }
}
