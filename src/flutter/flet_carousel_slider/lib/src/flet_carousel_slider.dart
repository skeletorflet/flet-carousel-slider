import 'package:flet/flet.dart';
import 'package:flutter/material.dart';
import 'package:flutter/gestures.dart';
import 'package:carousel_slider/carousel_slider.dart';

class FletCarouselSliderControl extends StatefulWidget {
  final Control control;

  FletCarouselSliderControl({Key? key, required this.control})
      : super(key: key ?? ValueKey("control_${control.id}"));

  @override
  State<FletCarouselSliderControl> createState() =>
      _FletCarouselSliderControlState();
}

class _FletCarouselSliderControlState extends State<FletCarouselSliderControl>
    with FletStoreMixin {
  late CarouselSliderController _carouselController;
  int _currentPage = 0;
  bool _autoPlay = false;

  @override
  void initState() {
    super.initState();
    _carouselController = CarouselSliderController();
    _currentPage = widget.control.getInt("initial_page", 0)!;
    _autoPlay = widget.control.getBool("auto_play", false)!;
    widget.control.addInvokeMethodListener(_invokeMethod);
  }

  @override
  void dispose() {
    widget.control.removeInvokeMethodListener(_invokeMethod);
    super.dispose();
  }

  Future<dynamic> _invokeMethod(String name, dynamic args) async {
    debugPrint("FletCarouselSlider.$name($args)");
    switch (name) {
      case "next_page":
        final int duration =
            int.tryParse(args["duration"]?.toString() ?? "") ?? 300;
        final String curve = args["curve"]?.toString() ?? "linear";
        _carouselController.nextPage(
          duration: Duration(milliseconds: duration),
          curve: parseCurve(curve, Curves.linear)!,
        );
        return null;

      case "previous_page":
        final int duration =
            int.tryParse(args["duration"]?.toString() ?? "") ?? 300;
        final String curve = args["curve"]?.toString() ?? "linear";
        _carouselController.previousPage(
          duration: Duration(milliseconds: duration),
          curve: parseCurve(curve, Curves.linear)!,
        );
        return null;

      case "jump_to_page":
        final int page = int.tryParse(args["page"]?.toString() ?? "") ?? 0;
        _carouselController.jumpToPage(page);
        return null;

      case "animate_to_page":
        final int page = int.tryParse(args["page"]?.toString() ?? "") ?? 0;
        final int duration =
            int.tryParse(args["duration"]?.toString() ?? "") ?? 300;
        final String curve = args["curve"]?.toString() ?? "linear";
        _carouselController.animateToPage(
          page,
          duration: Duration(milliseconds: duration),
          curve: parseCurve(curve, Curves.linear)!,
        );
        return null;

      case "get_current_page":
        return _currentPage;

      case "start_auto_play":
        setState(() {
          _autoPlay = true;
          widget.control.updateProperties({"auto_play": true});
        });
        return null;

      case "stop_auto_play":
        setState(() {
          _autoPlay = false;
          widget.control.updateProperties({"auto_play": false});
        });
        return null;

      default:
        throw Exception("Unknown FletCarouselSlider method: $name");
    }
  }

  CenterPageEnlargeStrategy _getEnlargeStrategy(String? strategy) {
    switch (strategy?.toLowerCase()) {
      case "scale":
        return CenterPageEnlargeStrategy.scale;
      case "height":
        return CenterPageEnlargeStrategy.height;
      case "zoom":
        return CenterPageEnlargeStrategy.zoom;
      default:
        return CenterPageEnlargeStrategy.scale;
    }
  }

  Axis _getScrollDirection(String? direction) {
    switch (direction?.toLowerCase()) {
      case "vertical":
        return Axis.vertical;
      case "horizontal":
      default:
        return Axis.horizontal;
    }
  }

  void _onPageChanged(int index, CarouselPageChangedReason reason) {
    setState(() {
      _currentPage = index;
    });

    // Only trigger event if handler is registered
    if (widget.control.getBool("on_page_changed", false)!) {
      final eventData = {
        "index": index,
        "reason": reason.toString().split('.').last,
      };
      widget.control.triggerEvent("page_changed", eventData);
    }
  }

  void _onScrolled(double? position) {
    // Only trigger event if handler is registered
    if (widget.control.getBool("on_scrolled", false)!) {
      final eventData = {
        "position": position,
      };
      widget.control.triggerEvent("scrolled", eventData);
    }
  }

  @override
  Widget build(BuildContext context) {
    debugPrint("FletCarouselSlider build: ${widget.control.id}");

    // Build carousel items from children with name starting with "item_"

    List<Widget> carouselItems = widget.control.buildWidgets("items");

    // If no items provided, show placeholder
    if (carouselItems.isEmpty) {
      carouselItems = [
        Container(
          child: const Center(
            child: Text(
              "No items provided",
              style: TextStyle(fontSize: 16, color: Colors.grey),
            ),
          ),
        ),
      ];
    }

    // Parse carousel options (use snake_case to match Python property names)
    final double? height = widget.control.getDouble("height");
    final double aspectRatio =
        widget.control.getDouble("aspect_ratio") ?? 16 / 9;
    final double viewportFraction =
        widget.control.getDouble("viewport_fraction") ?? 0.8;
    final int initialPage = widget.control.getInt("initial_page") ?? 0;
    final bool enableInfiniteScroll =
        widget.control.getBool("enable_infinite_scroll") ?? true;
    final bool animateToClosest =
        widget.control.getBool("animate_to_closest") ?? true;
    final bool reverse = widget.control.getBool("reverse") ?? false;
    // Use internal _autoPlay flag if method calls changed it during runtime
    final bool autoPlay = _autoPlay;
    final int autoPlayInterval =
        widget.control.getInt("auto_play_interval") ?? 4000;
    // Parse auto play animation duration and curve from Python's serialized values
    final int autoPlayAnimationDuration =
        widget.control.getInt("auto_play_animation_duration") ?? 800;
    final Curve autoPlayCurveObj =
        widget.control.getCurve("auto_play_curve", Curves.fastOutSlowIn)!;
    final bool enlargeCenterPage =
        widget.control.getBool("enlarge_center_page") ?? false;
    final double enlargeFactor =
        widget.control.getDouble("enlarge_factor") ?? 0.3;
    final String enlargeStrategy =
        widget.control.getString("enlarge_strategy") ?? "scale";
    final bool pageSnapping = widget.control.getBool("page_snapping") ?? true;
    final String scrollDirection =
        widget.control.getString("scroll_direction") ?? "horizontal";
    final bool pauseAutoPlayOnTouch =
        widget.control.getBool("pause_auto_play_on_touch") ?? true;
    final bool pauseAutoPlayOnManualNavigate =
        widget.control.getBool("pause_auto_play_on_manual_navigate") ?? true;
    final bool pauseAutoPlayInFiniteScroll =
        widget.control.getBool("pause_auto_play_in_finite_scroll") ?? false;
    final bool disableCenter =
        widget.control.getBool("disable_center") ?? false;
    final bool padEnds = widget.control.getBool("pad_ends") ?? true;
    final Clip clipBehavior =
        widget.control.getClipBehavior("clip_behavior", Clip.hardEdge)!;

    // Check if user wants scroll events (to avoid spam)
    final bool enableScrollEvents =
        widget.control.getBool("enable_scroll_events") ?? false;
    // Configure scroll physics for vertical carousels to prevent conflicts
    ScrollPhysics? scrollPhysics;
    if (_getScrollDirection(scrollDirection) == Axis.vertical) {
      // Use ClampingScrollPhysics for vertical carousels to prevent bounce conflicts
      scrollPhysics = const ClampingScrollPhysics();
    }

    // Create CarouselOptions
    final CarouselOptions options = CarouselOptions(
      height: height,
      aspectRatio: aspectRatio,
      viewportFraction: viewportFraction,
      initialPage: initialPage,
      enableInfiniteScroll: enableInfiniteScroll,
      animateToClosest: animateToClosest,
      reverse: reverse,
      autoPlay: autoPlay,
      autoPlayInterval: Duration(milliseconds: autoPlayInterval),
      autoPlayAnimationDuration:
          Duration(milliseconds: autoPlayAnimationDuration),
      autoPlayCurve: autoPlayCurveObj,
      enlargeCenterPage: enlargeCenterPage,
      enlargeFactor: enlargeFactor,
      enlargeStrategy: _getEnlargeStrategy(enlargeStrategy),
      pageSnapping: pageSnapping,
      scrollDirection: _getScrollDirection(scrollDirection),
      scrollPhysics: scrollPhysics,
      pauseAutoPlayOnTouch: pauseAutoPlayOnTouch,
      pauseAutoPlayOnManualNavigate: pauseAutoPlayOnManualNavigate,
      pauseAutoPlayInFiniteScroll: pauseAutoPlayInFiniteScroll,
      disableCenter: disableCenter,
      padEnds: padEnds,
      clipBehavior: clipBehavior,
      onPageChanged: _onPageChanged,
      onScrolled: enableScrollEvents ? _onScrolled : null,
    );

    // Create the CarouselSlider widget
    Widget carouselSlider = CarouselSlider(
      items: carouselItems,
      carouselController: _carouselController,
      options: options,
    );

    // For vertical carousels, wrap with Listener to handle mouse wheel better
    if (_getScrollDirection(scrollDirection) == Axis.vertical) {
      carouselSlider = Listener(
        onPointerSignal: (pointerSignal) {
          if (pointerSignal is PointerScrollEvent) {
            // Handle mouse wheel for vertical carousel
            if (pointerSignal.scrollDelta.dy > 0) {
              // Scroll down -> next page
              _carouselController.nextPage(
                duration: const Duration(milliseconds: 300),
                curve: Curves.easeInOut,
              );
            } else if (pointerSignal.scrollDelta.dy < 0) {
              // Scroll up -> previous page
              _carouselController.previousPage(
                duration: const Duration(milliseconds: 300),
                curve: Curves.easeInOut,
              );
            }
          }
        },
        child: carouselSlider,
      );
    }

    return LayoutControl(control: widget.control, child: carouselSlider);
  }
}
