from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parent
PROJECTS = ROOT / "projects"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def copy_tree(src, dst):
    dst.mkdir(parents=True, exist_ok=True)
    for item in src.iterdir():
        if item.is_file():
            shutil.copy2(item, dst / item.name)


def ensure_pubspec_assets(project, lines):
    pubspec = PROJECTS / project / "pubspec.yaml"
    text = pubspec.read_text(encoding="utf-8")
    marker = "\nflutter:\n"
    pos = text.rfind(marker)
    if pos == -1:
        raise RuntimeError(f"Missing flutter section in {pubspec}")
    flutter_start = pos + 1
    if "  assets:\n" in text[flutter_start:]:
        for asset in lines:
            if f"    - {asset}\n" not in text:
                text += f"\n    - {asset}\n"
    else:
        insert_at = flutter_start + len("flutter:\n")
        text = text[:insert_at] + "  assets:\n" + "".join(f"    - {a}\n" for a in lines) + text[insert_at:]
    pubspec.write_text(text, encoding="utf-8")


def main():
    # Chapter 02
    write(PROJECTS / "chapter02_widget_tree_counter/lib/main.dart", r"""
import 'package:flutter/material.dart';

void main() {
  runApp(const WidgetTreeCounterApp());
}

class WidgetTreeCounterApp extends StatelessWidget {
  const WidgetTreeCounterApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Widget Tree Counter',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: const CounterHomePage(),
    );
  }
}

class CounterHomePage extends StatefulWidget {
  const CounterHomePage({super.key});

  @override
  State<CounterHomePage> createState() => _CounterHomePageState();
}

class _CounterHomePageState extends State<CounterHomePage> {
  int _counter = 0;

  void _incrementCounter() {
    setState(() {
      _counter++;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Chapter 2: Widget Tree'),
        centerTitle: true,
        backgroundColor: Theme.of(context).colorScheme.primary,
        foregroundColor: Colors.white,
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: _incrementCounter,
        tooltip: 'Increment',
        child: const Icon(Icons.add),
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(Icons.account_tree, size: 72, color: Colors.indigo),
              const SizedBox(height: 20),
              const Text(
                'MaterialApp -> Scaffold -> Center -> Column -> Text',
                textAlign: TextAlign.center,
                style: TextStyle(fontSize: 18, fontWeight: FontWeight.w600),
              ),
              const SizedBox(height: 16),
              Text(
                'Counter value: $_counter',
                style: Theme.of(context).textTheme.headlineMedium,
              ),
              const SizedBox(height: 12),
              const Text(
                'Press the floating action button to trigger setState() and rebuild the visible counter.',
                textAlign: TextAlign.center,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
""")

    # Chapter 03 Part 1
    copy_tree(SRC / "Chapter 3- Part 1-Assets", PROJECTS / "chapter03_part1_dice_roller/assets/images")
    ensure_pubspec_assets("chapter03_part1_dice_roller", ["assets/images/"])
    write(PROJECTS / "chapter03_part1_dice_roller/lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'gradient_container.dart';

void main() {
  runApp(const DiceRollerApp());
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
""")
    write(PROJECTS / "chapter03_part1_dice_roller/lib/styled_text.dart", r"""
import 'package:flutter/material.dart';

class StyledText extends StatelessWidget {
  const StyledText(this.text, {super.key});

  final String text;

  @override
  Widget build(BuildContext context) {
    return Text(
      text,
      textAlign: TextAlign.center,
      style: const TextStyle(
        color: Colors.white,
        fontSize: 26,
        fontWeight: FontWeight.bold,
      ),
    );
  }
}
""")
    write(PROJECTS / "chapter03_part1_dice_roller/lib/gradient_container.dart", r"""
import 'package:flutter/material.dart';
import 'dice_roller.dart';

class GradientContainer extends StatelessWidget {
  const GradientContainer(this.color1, this.color2, {super.key});

  final Color color1;
  final Color color2;

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: BoxDecoration(
        gradient: LinearGradient(
          colors: [color1, color2],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
      ),
      child: const Center(child: DiceRoller()),
    );
  }
}
""")
    write(PROJECTS / "chapter03_part1_dice_roller/lib/dice_roller.dart", r"""
import 'dart:math';
import 'package:flutter/material.dart';
import 'styled_text.dart';

final randomizer = Random();

class DiceRoller extends StatefulWidget {
  const DiceRoller({super.key});

  @override
  State<DiceRoller> createState() => _DiceRollerState();
}

class _DiceRollerState extends State<DiceRoller> {
  var currentDiceRoll = 2;

  void rollDice() {
    setState(() {
      currentDiceRoll = randomizer.nextInt(6) + 1;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const StyledText('Chapter 3 Part 1\nDice Roller'),
        const SizedBox(height: 28),
        Image.asset(
          'assets/images/dice-$currentDiceRoll.png',
          width: 190,
        ),
        const SizedBox(height: 28),
        ElevatedButton.icon(
          onPressed: rollDice,
          icon: const Icon(Icons.casino),
          label: const Text('Roll Dice'),
        ),
      ],
    );
  }
}
""")

    # Chapter 03 Part 2
    c3p2 = PROJECTS / "chapter03_part2_restaurant_app"
    (c3p2 / "assets/icons").mkdir(parents=True, exist_ok=True)
    (c3p2 / "assets/images").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "Chapter 3- Part 2-Assets").iterdir():
        if f.suffix.lower() == ".svg":
            shutil.copy2(f, c3p2 / "assets/icons" / f.name.lower())
        elif f.suffix.lower() in [".jpg", ".png"]:
            shutil.copy2(f, c3p2 / "assets/images" / f.name)
    ensure_pubspec_assets("chapter03_part2_restaurant_app", ["assets/icons/", "assets/images/"])
    write(c3p2 / "lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const RestaurantApp());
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
""")
    write(c3p2 / "lib/models/category.dart", r"""
import 'package:flutter/material.dart';

class CategoryModel {
  final String name;
  final String iconPath;
  final Color boxColor;

  CategoryModel({
    required this.name,
    required this.iconPath,
    required this.boxColor,
  });

  static List<CategoryModel> getCategories() {
    return [
      CategoryModel(name: 'Salad', iconPath: 'assets/icons/salad.svg', boxColor: const Color(0xff92A3FD)),
      CategoryModel(name: 'Cake', iconPath: 'assets/icons/cake.svg', boxColor: const Color(0xffC58BF2)),
      CategoryModel(name: 'Pie', iconPath: 'assets/icons/pie.svg', boxColor: const Color(0xff92A3FD)),
    ];
  }
}
""")
    write(c3p2 / "lib/models/diet.dart", r"""
import 'package:flutter/material.dart';

class DietModel {
  final String name;
  final String iconPath;
  final String level;
  final String duration;
  final String calorie;
  final Color boxColor;

  DietModel({
    required this.name,
    required this.iconPath,
    required this.level,
    required this.duration,
    required this.calorie,
    required this.boxColor,
  });

  static List<DietModel> getDiets() {
    return [
      DietModel(
        name: 'Honey Pancake',
        iconPath: 'assets/images/honey-pancake.jpg',
        level: 'Easy',
        duration: '30 mins',
        calorie: '180 kcal',
        boxColor: const Color(0xff92A3FD),
      ),
      DietModel(
        name: 'Canai Bread',
        iconPath: 'assets/images/canai-bread.jpg',
        level: 'Medium',
        duration: '45 mins',
        calorie: '230 kcal',
        boxColor: const Color(0xffC58BF2),
      ),
    ];
  }
}
""")
    write(c3p2 / "lib/homepage.dart", r"""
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
              color: category.boxColor.withOpacity(0.24),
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
              boxShadow: [BoxShadow(color: Colors.black.withOpacity(0.06), blurRadius: 12, offset: const Offset(0, 6))],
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
""")

    # Chapter 04
    c4 = PROJECTS / "chapter04_contact_list_navigation"
    copy_tree(SRC / "Chapter 4-Assets", c4 / "assets/images")
    ensure_pubspec_assets("chapter04_contact_list_navigation", ["assets/images/"])
    write(c4 / "lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const ContactApp());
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
""")
    write(c4 / "lib/models/contact.dart", r"""
class Contact {
  final String name;
  final String phone;
  final String imagePath;

  const Contact({
    required this.name,
    required this.phone,
    required this.imagePath,
  });

  static List<Contact> getAllContacts() {
    return const [
      Contact(name: 'Aina Hassan', phone: '+60 12-400 1101', imagePath: 'assets/images/people-1.jpg'),
      Contact(name: 'Daniel Tan', phone: '+60 13-455 2202', imagePath: 'assets/images/people-2.jpg'),
      Contact(name: 'Mei Ling', phone: '+60 14-466 3303', imagePath: 'assets/images/people-3.jpg'),
      Contact(name: 'Raj Kumar', phone: '+60 16-477 4404', imagePath: 'assets/images/people-4.jpg'),
      Contact(name: 'Sofia Lee', phone: '+60 17-488 5505', imagePath: 'assets/images/people-5.jpg'),
    ];
  }
}
""")
    write(c4 / "lib/homepage.dart", r"""
import 'package:flutter/material.dart';
import 'detailspage.dart';
import 'models/contact.dart';

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    final contacts = Contact.getAllContacts();
    return Scaffold(
      appBar: AppBar(
        title: const Text('Contact List', style: TextStyle(color: Colors.white)),
        centerTitle: true,
        backgroundColor: Colors.blueAccent,
      ),
      body: ListView.builder(
        itemCount: contacts.length,
        itemBuilder: (context, index) {
          final contact = contacts[index];
          return Card(
            margin: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: ListTile(
              leading: CircleAvatar(backgroundImage: AssetImage(contact.imagePath), radius: 28),
              title: Text(contact.name, style: const TextStyle(fontWeight: FontWeight.bold)),
              subtitle: Text(contact.phone),
              trailing: const Icon(Icons.chevron_right),
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (context) => ContactDetails(contact: contact)),
                );
              },
            ),
          );
        },
      ),
    );
  }
}
""")
    write(c4 / "lib/detailspage.dart", r"""
import 'package:flutter/material.dart';
import 'models/contact.dart';

class ContactDetails extends StatelessWidget {
  const ContactDetails({super.key, required this.contact});

  final Contact contact;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(contact.name, style: const TextStyle(color: Colors.white)),
        backgroundColor: Colors.blueAccent,
      ),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Container(
          alignment: Alignment.center,
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              CircleAvatar(backgroundImage: AssetImage(contact.imagePath), radius: 86),
              const SizedBox(height: 18),
              Text(contact.name, style: const TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
              const SizedBox(height: 14),
              Text(contact.phone, style: const TextStyle(fontSize: 20, color: Colors.black54)),
            ],
          ),
        ),
      ),
    );
  }
}
""")

    # Chapter 05
    c5 = PROJECTS / "chapter05_food_category_grid"
    copy_tree(SRC / "Chapter 5-Assets", c5 / "assets/images")
    ensure_pubspec_assets("chapter05_food_category_grid", ["assets/images/"])
    write(c5 / "lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'screens/menu_page.dart';

void main() {
  runApp(const FoodCategoryApp());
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
""")
    write(c5 / "lib/models/category.dart", r"""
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
""")
    write(c5 / "lib/widgets/category_grid_item.dart", r"""
import 'package:flutter/material.dart';
import '../models/category.dart';

class CategoryGridItem extends StatelessWidget {
  const CategoryGridItem({
    super.key,
    required this.category,
    required this.onSelectCategory,
  });

  final Category category;
  final void Function() onSelectCategory;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onSelectCategory,
      splashColor: Theme.of(context).primaryColor,
      borderRadius: BorderRadius.circular(16),
      child: Container(
        padding: const EdgeInsets.all(16),
        alignment: Alignment.center,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          image: DecorationImage(
            image: AssetImage(category.imagePath),
            fit: BoxFit.cover,
            colorFilter: ColorFilter.mode(category.color.withOpacity(0.52), BlendMode.srcATop),
          ),
        ),
        child: Text(
          category.title,
          textAlign: TextAlign.center,
          style: const TextStyle(color: Colors.white, fontSize: 25, fontWeight: FontWeight.bold),
        ),
      ),
    );
  }
}
""")
    write(c5 / "lib/screens/menu_page.dart", r"""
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
""")
    write(c5 / "lib/screens/details_page.dart", r"""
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
""")

    # Chapter 06
    write(PROJECTS / "chapter06_bmi_calculator/lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const BmiApp());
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
""")
    write(PROJECTS / "chapter06_bmi_calculator/lib/homepage.dart", r"""
import 'package:flutter/material.dart';

class BMICalculator extends StatefulWidget {
  const BMICalculator({super.key});

  @override
  State<BMICalculator> createState() => _BMICalculatorState();
}

class _BMICalculatorState extends State<BMICalculator> {
  final TextEditingController heightController = TextEditingController();
  final TextEditingController weightController = TextEditingController();
  double bmi = 0;
  bool showBmi = false;

  String get category {
    if (bmi == 0) return '';
    if (bmi < 18.5) return 'Underweight';
    if (bmi < 25) return 'Normal';
    if (bmi < 30) return 'Overweight';
    return 'Obese';
  }

  void calculateBmi() {
    final heightCm = double.tryParse(heightController.text) ?? 0;
    final weightKg = double.tryParse(weightController.text) ?? 0;
    setState(() {
      if (heightCm <= 0 || weightKg <= 0) {
        bmi = 0;
        showBmi = false;
        return;
      }
      final heightM = heightCm / 100;
      bmi = weightKg / (heightM * heightM);
      showBmi = true;
    });
  }

  @override
  void dispose() {
    heightController.dispose();
    weightController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('BMI Calculator', style: TextStyle(color: Colors.white)),
        backgroundColor: Colors.deepPurple,
        centerTitle: true,
      ),
      body: Padding(
        padding: const EdgeInsets.all(22),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            TextField(
              controller: heightController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Height (cm)', prefixIcon: Icon(Icons.height), border: OutlineInputBorder()),
            ),
            const SizedBox(height: 18),
            TextField(
              controller: weightController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Weight (kg)', prefixIcon: Icon(Icons.monitor_weight), border: OutlineInputBorder()),
            ),
            const SizedBox(height: 18),
            ElevatedButton(
              onPressed: calculateBmi,
              style: ElevatedButton.styleFrom(backgroundColor: Colors.deepPurple, foregroundColor: Colors.white, padding: const EdgeInsets.all(16)),
              child: const Text('Calculate BMI'),
            ),
            const SizedBox(height: 28),
            showBmi
                ? Container(
                    padding: const EdgeInsets.all(22),
                    decoration: BoxDecoration(color: Colors.deepPurple.shade50, borderRadius: BorderRadius.circular(18)),
                    child: Column(
                      children: [
                        Text('BMI: ${bmi.toStringAsFixed(2)}', style: const TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
                        const SizedBox(height: 8),
                        Text(category, style: const TextStyle(fontSize: 20)),
                      ],
                    ),
                  )
                : const Text('Enter height and weight, then calculate.', textAlign: TextAlign.center, style: TextStyle(color: Colors.black54)),
          ],
        ),
      ),
    );
  }
}
""")

    # Chapter 07
    write(PROJECTS / "chapter07_sqlite_notes_crud/lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const MaterialApp(
    debugShowCheckedModeBanner: false,
    home: HomePage(),
  ));
}
""")
    write(PROJECTS / "chapter07_sqlite_notes_crud/lib/db_service.dart", r"""
import 'package:sqflite/sqflite.dart';

class DatabaseService {
  static Future<void> createTable(Database database) async {
    await database.execute('''
      CREATE TABLE items(
        id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
        title TEXT,
        description TEXT
      )
    ''');
  }

  static Future<Database> db() async {
    return openDatabase(
      'notes.db',
      version: 1,
      onCreate: (Database database, int version) async {
        await createTable(database);
      },
    );
  }

  static Future<int> createItem(String title, String description) async {
    final db = await DatabaseService.db();
    final data = {'title': title, 'description': description};
    return db.insert('items', data, conflictAlgorithm: ConflictAlgorithm.replace);
  }

  static Future<List<Map<String, dynamic>>> getItems() async {
    final db = await DatabaseService.db();
    return db.query('items', orderBy: 'id');
  }

  static Future<void> deleteItem(int id) async {
    final db = await DatabaseService.db();
    await db.delete('items', where: 'id = ?', whereArgs: [id]);
  }

  static Future<int> updateItem(int id, String title, String description) async {
    final db = await DatabaseService.db();
    final data = {'title': title, 'description': description};
    return db.update('items', data, where: 'id = ?', whereArgs: [id]);
  }
}
""")
    write(PROJECTS / "chapter07_sqlite_notes_crud/lib/homepage.dart", r"""
import 'package:flutter/material.dart';
import 'db_service.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  List<Map<String, dynamic>> _notes = [];
  final TextEditingController _titleController = TextEditingController();
  final TextEditingController _descriptionController = TextEditingController();

  @override
  void initState() {
    super.initState();
    _refreshNotes();
  }

  @override
  void dispose() {
    _titleController.dispose();
    _descriptionController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My Notes', style: TextStyle(color: Colors.white, fontSize: 25)),
        backgroundColor: Colors.blueAccent,
        centerTitle: true,
      ),
      floatingActionButton: FloatingActionButton(
        child: const Icon(Icons.add),
        onPressed: () {
          _titleController.clear();
          _descriptionController.clear();
          _showModal(null);
        },
      ),
      body: _notes.isEmpty
          ? const Center(child: Text('No local notes yet. Tap + to create one.'))
          : ListView.builder(
              itemCount: _notes.length,
              itemBuilder: (context, index) => Card(
                color: Colors.orange[200],
                margin: const EdgeInsets.all(15),
                child: ListTile(
                  title: Text(_notes[index]['title'] ?? ''),
                  subtitle: Text(_notes[index]['description'] ?? ''),
                  trailing: SizedBox(
                    width: 100,
                    child: Row(
                      children: [
                        IconButton(
                          icon: const Icon(Icons.edit),
                          onPressed: () {
                            _titleController.text = _notes[index]['title'] ?? '';
                            _descriptionController.text = _notes[index]['description'] ?? '';
                            _showModal(_notes[index]['id']);
                          },
                        ),
                        IconButton(
                          icon: const Icon(Icons.delete),
                          onPressed: () async {
                            await DatabaseService.deleteItem(_notes[index]['id']);
                            _refreshNotes();
                          },
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
    );
  }

  Widget modalComponent(int? id) {
    return Container(
      padding: EdgeInsets.only(top: 15, left: 15, right: 15, bottom: MediaQuery.of(context).viewInsets.bottom + 20),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.end,
        children: [
          TextField(controller: _titleController, decoration: const InputDecoration(hintText: 'Title')),
          const SizedBox(height: 10),
          TextField(controller: _descriptionController, decoration: const InputDecoration(hintText: 'Description')),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: () async {
              if (_titleController.text.trim().isEmpty && _descriptionController.text.trim().isEmpty) return;
              if (id == null) {
                await _addItem();
              } else {
                await _updateItem(id);
              }
              _titleController.clear();
              _descriptionController.clear();
              if (mounted) Navigator.of(context).pop();
            },
            style: ElevatedButton.styleFrom(backgroundColor: Colors.purple),
            child: Text(id == null ? 'Create New' : 'Update', style: const TextStyle(color: Colors.white)),
          ),
        ],
      ),
    );
  }

  void _showModal(int? id) {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      builder: (BuildContext context) => modalComponent(id),
    );
  }

  void _refreshNotes() async {
    final data = await DatabaseService.getItems();
    setState(() {
      _notes = data;
    });
  }

  Future<void> _addItem() async {
    await DatabaseService.createItem(_titleController.text, _descriptionController.text);
    _refreshNotes();
  }

  Future<void> _updateItem(int id) async {
    await DatabaseService.updateItem(id, _titleController.text, _descriptionController.text);
    _refreshNotes();
  }
}
""")

    # Chapter 08
    write(PROJECTS / "chapter08_firebase_notes_crud/lib/main.dart", r"""
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp();
  runApp(const NotesApp());
}

class NotesApp extends StatelessWidget {
  const NotesApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Firebase Notes',
      home: NotesHome(),
    );
  }
}

class NotesHome extends StatefulWidget {
  const NotesHome({super.key});

  @override
  State<NotesHome> createState() => _NotesHomeState();
}

class _NotesHomeState extends State<NotesHome> {
  final TextEditingController titleController = TextEditingController();
  final TextEditingController contentController = TextEditingController();

  @override
  void dispose() {
    titleController.dispose();
    contentController.dispose();
    super.dispose();
  }

  Future<void> addNote() async {
    if (titleController.text.trim().isEmpty && contentController.text.trim().isEmpty) return;
    await FirebaseFirestore.instance.collection('notes').add({
      'title': titleController.text.trim(),
      'content': contentController.text.trim(),
      'timestamp': FieldValue.serverTimestamp(),
    });
    titleController.clear();
    contentController.clear();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Firebase Notes', style: TextStyle(color: Colors.white)),
        backgroundColor: Colors.deepOrange,
        centerTitle: true,
      ),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(8),
            child: TextField(controller: titleController, decoration: const InputDecoration(labelText: 'Title', border: OutlineInputBorder())),
          ),
          Padding(
            padding: const EdgeInsets.all(8),
            child: TextField(controller: contentController, decoration: const InputDecoration(labelText: 'Content', border: OutlineInputBorder())),
          ),
          ElevatedButton(onPressed: addNote, child: const Text('Add Note')),
          const Divider(),
          const Text('Live Firestore Notes', style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
          Expanded(
            child: StreamBuilder<QuerySnapshot>(
              stream: FirebaseFirestore.instance.collection('notes').orderBy('timestamp', descending: true).snapshots(),
              builder: (context, snapshot) {
                if (snapshot.hasError) return const Center(child: Text('Error loading notes'));
                if (!snapshot.hasData) return const Center(child: CircularProgressIndicator());
                if (snapshot.data!.docs.isEmpty) return const Center(child: Text('No notes found yet.'));
                final notes = snapshot.data!.docs;
                return ListView.builder(
                  itemCount: notes.length,
                  itemBuilder: (context, index) {
                    final note = notes[index];
                    return ListTile(
                      title: Text(note['title'] ?? ''),
                      subtitle: Text(note['content'] ?? ''),
                      trailing: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          IconButton(
                            icon: const Icon(Icons.edit, color: Colors.blue),
                            onPressed: () => _showEditDialog(note),
                          ),
                          IconButton(
                            icon: const Icon(Icons.delete, color: Colors.red),
                            onPressed: () {
                              FirebaseFirestore.instance.collection('notes').doc(note.id).delete();
                            },
                          ),
                        ],
                      ),
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),
    );
  }

  void _showEditDialog(QueryDocumentSnapshot note) {
    final editTitle = TextEditingController(text: note['title']);
    final editContent = TextEditingController(text: note['content']);
    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          title: const Text('Edit Note'),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(controller: editTitle, decoration: const InputDecoration(labelText: 'Title')),
              TextField(controller: editContent, decoration: const InputDecoration(labelText: 'Content')),
            ],
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(context), child: const Text('Cancel')),
            ElevatedButton(
              onPressed: () async {
                await FirebaseFirestore.instance.collection('notes').doc(note.id).update({
                  'title': editTitle.text,
                  'content': editContent.text,
                });
                if (context.mounted) Navigator.pop(context);
              },
              child: const Text('Save'),
            ),
          ],
        );
      },
    );
  }
}
""")
    write(PROJECTS / "chapter08_firebase_notes_crud/SETUP_NOTES.md", r"""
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
""")

    # Chapter 09
    write(PROJECTS / "chapter09_kl_landmark_explorer/lib/main.dart", r"""
import 'package:flutter/material.dart';
import 'homepage.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: HomePage(),
    );
  }
}
""")
    write(PROJECTS / "chapter09_kl_landmark_explorer/lib/homepage.dart", r"""
import 'package:flutter/material.dart';
import 'package:flutter_map/flutter_map.dart';
import 'package:latlong2/latlong.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  final MapController _mapController = MapController();
  static const LatLng _klCenter = LatLng(3.153, 101.703);
  static const LatLng _twinTowers = LatLng(3.1579, 101.7116);
  static const LatLng _klTower = LatLng(3.1528, 101.7039);
  static const LatLng _merdeka = LatLng(3.1487, 101.6935);
  static const LatLng _centralMarket = LatLng(3.1456, 101.6969);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.indigo,
        foregroundColor: Colors.white,
        title: const Text('KL Landmark Explorer', style: TextStyle(fontSize: 20)),
      ),
      body: _buildMap(),
      floatingActionButton: FloatingActionButton(
        backgroundColor: Colors.indigo,
        onPressed: () => _mapController.move(_klCenter, 14),
        child: const Icon(Icons.my_location, color: Colors.white),
      ),
    );
  }

  Widget _buildMap() {
    return FlutterMap(
      mapController: _mapController,
      options: const MapOptions(
        initialCenter: _klCenter,
        initialZoom: 14,
        minZoom: 4,
        maxZoom: 19,
        interactionOptions: InteractionOptions(
          flags: InteractiveFlag.all & ~InteractiveFlag.doubleTapZoom,
        ),
      ),
      children: [
        TileLayer(
          urlTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
          userAgentPackageName: 'com.example.chapter09_kl_landmark_explorer',
        ),
        MarkerLayer(
          markers: [
            _landmarkMarker(_twinTowers, 'Petronas Twin Towers (3.1579, 101.7116)', Colors.red),
            _landmarkMarker(_klTower, 'KL Tower (3.1528, 101.7039)', Colors.green),
            _landmarkMarker(_merdeka, 'Merdeka Square (3.1487, 101.6935)', Colors.blue),
            _landmarkMarker(_centralMarket, 'Central Market (3.1456, 101.6969)', Colors.purple),
          ],
        ),
        const RichAttributionWidget(
          attributions: [
            TextSourceAttribution('OpenStreetMap contributors'),
          ],
        ),
      ],
    );
  }

  Marker _landmarkMarker(LatLng point, String name, Color color) {
    return Marker(
      point: point,
      width: 60,
      height: 60,
      alignment: Alignment.topCenter,
      child: GestureDetector(
        onTap: () {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text(name), duration: const Duration(seconds: 2)),
          );
        },
        child: Icon(Icons.location_pin, size: 50, color: color),
      ),
    );
  }
}
""")

    # Evidence notes used by the report builder.
    write(ROOT / "qa_logs/chapter_scope_summary.md", r"""
# Chapter Scope Summary

- Chapter 1: Course introduction and mobile app development framework overview. No explicit Hands-On app was assigned, so it is documented as readiness/setup evidence.
- Chapter 2: Flutter setup, project creation, widgets, widget tree, stateful counter flow, and widget-tree drawing.
- Chapter 3 Part 1: First app concepts, gradient container, styled text, assets, stateless/stateful widgets, and dice roller interaction.
- Chapter 3 Part 2: Restaurant app UI with AppBar, search bar, image/icon assets, category ListView, and diet ListView.
- Chapter 4: Contact List app with ListView and Navigator-based detail screen.
- Chapter 5: Food Category app using GridView, category model, reusable grid item widget, and detail page extension.
- Chapter 6: BMI Calculator using TextField controllers, setState, and conditional display.
- Chapter 7: SQLite Notes CRUD app using sqflite, async/await, local database service, and modal add/edit form.
- Chapter 8: Firebase Notes CRUD app source and setup notes. Runtime cloud proof requires a real google-services.json.
- Chapter 9: KL Landmark Explorer map app using flutter_map, latlong2, OSM tiles, markers, snackbar, and MapController recentering.
""")


if __name__ == "__main__":
    main()
