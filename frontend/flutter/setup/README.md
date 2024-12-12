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
|   |   ├── get_storage_helper.dart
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
│   └── splash/
│       ├── component/
│       │   └── splash_section.dart
│       │
│       └── splash_view.dart
│
├── view_model/
│   └── splash_view_model.dart
│
└── main.dart
```

## Add GetX, GetStorage packages
```
flutter pub add get get_storage
```

common/core/binding.dart
```dart
import 'package:get/get.dart';
import '../../view_model/splash_view_model.dart';

class Binding extends Bindings {
  @override
  void dependencies() {
    Get.lazyPut(() => SplashViewModel());
  }
}
```

common/core/theme_helper.dart
```dart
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


router/app_route.dart
```dart
abstract class AppRoute {
  static const String splash = '/splash';
}
```

router/app_page.dart
```dart
import '/view/splash/splash_view.dart';
import 'app_route.dart';
import 'package:get/get.dart';

abstract class AppPage {
  static const initial = AppRoute.splash;

  static final routes = [
    GetPage(
      name: AppRoute.splash,
      page: () => const SplashView(),
    )
  ];
}

```

main.dart
```dart
import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:naya/common/core/binding.dart';
import 'package:naya/route/app_page.dart';
import 'package:naya/view/splash_view.dart';

import 'common/helper/theme_helper.dart';
import 'common/localization/language.dart';

void main() {
  runApp(const NayaApp());
}

class NayaApp extends StatelessWidget {
  const NayaApp({super.key});

  @override
  Widget build(BuildContext context) {
    return GetMaterialApp(
      debugShowCheckedModeBanner: false,
      translations: Language(),
      locale: const Locale("en", "US"),
      fallbackLocale: const Locale("en", "US"),
      initialBinding: Binding(),
      getPages: AppPage.routes,
      theme: ThemeHelper.lightTheme,
      darkTheme: ThemeHelper.darkTheme,
      home: const SplashView(),
    );
  }
}

```
