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
