# Flutter Project File Structure

## File Structure Overview
```
lib/
│
├── common/
│   ├── core/
│   │   └── binding.dart
│   │
│   ├── helper/
│   │   └── theme_helper.dart
│   │
│   └── localization/
│       ├── app_text.dart
│       ├── bn_bd.dart
│       ├── en_us.dart
│       └── language.dart
│
├── router/
│   ├── app_page.dart
│   └── app_route.dart
│
├── model/
│   └── <data models and business logic>
│
├── view/
│   └── <UI components and screens>
│
├── view_model/
│   └── <state management and business logic>
│
└── main.dart
```

## Add GetX package
```
flutter pub add get
```

common/core/binding.dart
```dart
import 'package:get/get.dart';
import 'package:naya/view_model/splash_view_model.dart';

class Binding extends Bindings {
  @override
  void dependencies() {
    Get.lazyPut(() => SplashViewModel());
  }
}
```

common/localization/app_text.dart
```dart
```

common/localization/bn_bd.dart
```dart
Map<String, String> bnBD = {
  "welcome": "স্বাগতম"
};
```

common/localization/en_us.dart
```dart
Map<String, String> enUS = {
  "welcome": "Welcome"
};
```

common/localization/language.dart
```dart
import 'package:get/get.dart';
import 'bn_bd.dart';
import 'en_us.dart';

class Language extends Translations {
  @override
  Map<String, Map<String, String>> get keys => {
        'en_US': enUS,
        'bn_BD': bnBD,
      };
}
```
main.dart
```dart
import 'package:flutter/material.dart';
import 'package:get/get.dart';

import 'common/localization/language.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return GetMaterialApp(
      translations: Language(),
      locale: const Locale("en", "US"),
      
    );
  }
}
```
