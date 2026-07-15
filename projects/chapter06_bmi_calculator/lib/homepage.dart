import 'package:flutter/material.dart';

class BMICalculator extends StatefulWidget {
  const BMICalculator({super.key});

  @override
  State<BMICalculator> createState() => _BMICalculatorState();
}

class _BMICalculatorState extends State<BMICalculator> {
  final TextEditingController heightController = TextEditingController(text: '170');
  final TextEditingController weightController = TextEditingController(text: '65');
  double bmi = 65 / (1.70 * 1.70);
  bool showBmi = true;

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
