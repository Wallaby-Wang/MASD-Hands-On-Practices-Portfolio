import 'package:flutter/material.dart';

class Category {
  final String id;
  final String title;
  final Color color;
  final String imagePath;
  final double rating;
  final String foodName;
  final String description;

  const Category({
    required this.id,
    required this.title,
    required this.color,
    required this.imagePath,
    required this.rating,
    required this.foodName,
    required this.description,
  });

  static List<Category> getAllCategories() {
    return const [
      Category(id: 'c1', title: 'Italian', color: Colors.purple, imagePath: 'assets/images/italian.jpg', rating: 4.5, foodName: 'Lasagna', description: 'A layered Italian dish with pasta sheets, rich sauce, bechamel and cheese.'),
      Category(id: 'c2', title: 'French', color: Colors.amber, imagePath: 'assets/images/french.jpg', rating: 4.3, foodName: 'Quiche', description: 'A savory French tart with egg custard, cheese, vegetables or meat.'),
      Category(id: 'c3', title: 'Chinese', color: Colors.blue, imagePath: 'assets/images/chinese.jpg', rating: 4.4, foodName: 'Dumplings', description: 'Soft dough parcels filled with meat, vegetables or seafood.'),
      Category(id: 'c4', title: 'Indian', color: Colors.green, imagePath: 'assets/images/indian.jpg', rating: 4.7, foodName: 'Pani Puri', description: 'A crisp street snack filled with potato, chickpeas, chutney and spiced water.'),
      Category(id: 'c5', title: 'Korean', color: Colors.pink, imagePath: 'assets/images/korean.jpg', rating: 4.6, foodName: 'Tteokbokki', description: 'Chewy rice cakes cooked in a spicy and sweet gochujang sauce.'),
      Category(id: 'c6', title: 'Mexican', color: Colors.teal, imagePath: 'assets/images/mexican.jpg', rating: 4.5, foodName: 'Burrito', description: 'A warm tortilla wrapped around rice, beans, meat, cheese and vegetables.'),
    ];
  }
}
