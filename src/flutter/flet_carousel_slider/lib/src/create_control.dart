import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';

import 'flet_carousel_slider.dart';

class Extension extends FletExtension {
  @override
  void ensureInitialized() {
    // nothing to initialize
  }

  @override
  FletService? createService(Control control) {
    return null;
  }

  @override
  Widget? createWidget(Key? key, Control control) {
    switch (control.type) {
      case "flet_carousel_slider":
        return FletCarouselSliderControl(key: key, control: control);
      default:
        return null;
    }
  }
}
