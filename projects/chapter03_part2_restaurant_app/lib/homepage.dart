import 'package:flutter/material.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'models/category.dart';
import 'models/diet.dart';

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    final categories = CategoryModel.getCategories();
    final diets = DietModel.getDiets();

    return Scaffold(
      appBar: _appBarFunction(),
      backgroundColor: const Color(0xffF7F8FA),
      body: ListView(
        children: [
          _searchBar(),
          const SizedBox(height: 26),
          _sectionTitle('Category'),
          const SizedBox(height: 14),
          _categorySection(categories),
          const SizedBox(height: 28),
          _sectionTitle('Recommendation for Diet'),
          const SizedBox(height: 14),
          _dietSection(diets),
        ],
      ),
    );
  }

  AppBar _appBarFunction() {
    return AppBar(
      title: const Text('Food Menu', style: TextStyle(color: Colors.black, fontSize: 22, fontWeight: FontWeight.bold)),
      centerTitle: true,
      backgroundColor: Colors.white,
      elevation: 0,
      leading: Padding(
        padding: const EdgeInsets.all(12),
        child: SvgPicture.asset('assets/icons/left-arrow.svg'),
      ),
      actions: [
        Padding(
          padding: const EdgeInsets.all(12),
          child: SvgPicture.asset('assets/icons/filter-icon.svg'),
        ),
      ],
    );
  }

  Widget _sectionTitle(String title) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 20),
      child: Text(title, style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
    );
  }

  Widget _searchBar() {
    return Container(
      margin: const EdgeInsets.only(top: 24, left: 20, right: 20),
      padding: const EdgeInsets.symmetric(horizontal: 18),
      decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(16)),
      child: Row(
        children: [
          SvgPicture.asset('assets/icons/search-icon.svg', width: 20),
          const SizedBox(width: 12),
          const Expanded(
            child: TextField(
              decoration: InputDecoration(
                hintText: 'Search menu items',
                border: InputBorder.none,
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _categorySection(List<CategoryModel> categories) {
    return SizedBox(
      height: 120,
      child: ListView.separated(
        padding: const EdgeInsets.only(left: 20, right: 20),
        itemCount: categories.length,
        scrollDirection: Axis.horizontal,
        separatorBuilder: (context, index) => const SizedBox(width: 18),
        itemBuilder: (context, index) {
          final category = categories[index];
          return Container(
            width: 104,
            decoration: BoxDecoration(
              color: category.boxColor.withValues(alpha: 0.24),
              borderRadius: BorderRadius.circular(16),
            ),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Container(
                  height: 52,
                  width: 52,
                  padding: const EdgeInsets.all(10),
                  decoration: const BoxDecoration(color: Colors.white, shape: BoxShape.circle),
                  child: SvgPicture.asset(category.iconPath),
                ),
                const SizedBox(height: 10),
                Text(category.name, style: const TextStyle(fontWeight: FontWeight.w600)),
              ],
            ),
          );
        },
      ),
    );
  }

  Widget _dietSection(List<DietModel> diets) {
    return SizedBox(
      height: 270,
      child: ListView.separated(
        padding: const EdgeInsets.only(left: 20, right: 20),
        itemCount: diets.length,
        scrollDirection: Axis.horizontal,
        separatorBuilder: (context, index) => const SizedBox(width: 20),
        itemBuilder: (context, index) {
          final diet = diets[index];
          return Container(
            width: 218,
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(20),
              boxShadow: [BoxShadow(color: Colors.black.withValues(alpha: 0.06), blurRadius: 12, offset: const Offset(0, 6))],
            ),
            child: Column(
              children: [
                const SizedBox(height: 20),
                ClipRRect(
                  borderRadius: BorderRadius.circular(16),
                  child: Image.asset(diet.iconPath, height: 90, width: 120, fit: BoxFit.cover),
                ),
                const SizedBox(height: 14),
                Text(diet.name, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.bold)),
                const SizedBox(height: 6),
                Text('${diet.level} | ${diet.duration} | ${diet.calorie}', style: const TextStyle(color: Colors.grey)),
                const Spacer(),
                Container(
                  height: 44,
                  decoration: const BoxDecoration(
                    color: Colors.blueGrey,
                    borderRadius: BorderRadius.vertical(bottom: Radius.circular(20)),
                  ),
                  child: const Center(child: Text('View', style: TextStyle(color: Colors.white, fontWeight: FontWeight.w600))),
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}
