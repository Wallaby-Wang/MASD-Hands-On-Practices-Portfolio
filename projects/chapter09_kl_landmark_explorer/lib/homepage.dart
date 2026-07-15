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
