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
