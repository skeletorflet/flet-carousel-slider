from dataclasses import field
from enum import Enum
from typing import Any, Optional, List
import json
import flet as ft

__all__ = [
    "FletCarouselSlider",
    "CarouselPageChangedReason",
    "CenterPageEnlargeStrategy",
    "ScrollDirection",
    "EventData",
]


class EventData:
    """
    Event data class that allows both dict-style and attribute-style access.

    This class provides a convenient way to access event data using either
    attribute notation (data.index) or dictionary notation (data['index']).

    Attributes:
        Dynamic attributes are created based on the input data dictionary.
        Common attributes include:

        index (int): Page index for page change events
        reason (str): Reason for page change events
        position (float): Scroll position for scroll events

    Examples:
        ```python
        # Attribute-style access (recommended)
        def on_page_changed(data):
            print(f"Page: {data.index}, Reason: {data.reason}")

        # Dict-style access (backward compatibility)
        def on_page_changed(data):
            print(f"Page: {data['index']}, Reason: {data['reason']}")
        ```
    """

    def __init__(self, data_dict):
        """
        Initialize EventData with a dictionary.

        Args:
            data_dict (dict): Dictionary containing event data
        """
        self._data = data_dict
        # Set attributes dynamically from dict
        for key, value in data_dict.items():
            setattr(self, key, value)

    def __getitem__(self, key):
        """Allow dict-style access for backward compatibility."""
        return self._data[key]

    def __contains__(self, key):
        """Support 'in' operator."""
        return key in self._data

    def get(self, key, default=None):
        """Support dict.get() method."""
        return self._data.get(key, default)

    def __repr__(self):
        return f"EventData({self._data})"


class CarouselPageChangedReason(Enum):
    """
    Enum for carousel page changed reasons.
    """

    CONTROLLER = "controller"
    MANUAL = "manual"
    TIMED = "timed"


class CenterPageEnlargeStrategy(Enum):
    """
    Enum for center page enlarge strategy.
    """

    SCALE = "scale"
    HEIGHT = "height"
    ZOOM = "zoom"


class ScrollDirection(Enum):
    """
    Enum for scroll direction.
    """

    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"


@ft.control("flet_carousel_slider")
class FletCarouselSlider(ft.LayoutControl):
    """
    A powerful Flet control that wraps the Flutter carousel_slider package.

    This control provides a highly customizable carousel/slider widget with support for
    auto-play, infinite scrolling, multiple enlarge strategies, and comprehensive event handling.

    Features:
        - Auto-play with customizable intervals and animations
        - Multiple enlarge strategies (scale, zoom, height)
        - Infinite scroll support
        - Vertical and horizontal scrolling
        - Page change and scroll event callbacks
        - Real-time parameter updates
        - Native Flutter performance

    Examples:
        Basic usage:
        ```python
        import flet as ft
        from flet_carousel_slider import FletCarouselSlider

        def main(page: ft.Page):
            items = [
                ft.Container(
                    content=ft.Text(f"Page {i}", size=24),
                    bgcolor=ft.Colors.BLUE_400,
                    border_radius=10,
                    padding=20,
                )
                for i in range(5)
            ]

            carousel = FletCarouselSlider(
                items=items,
                height=300,
                auto_play=True,
                enlarge_center_page=True,
            )

            page.add(carousel)

        ft.app(main)
        ```

        Advanced usage with events:
        ```python
        def on_page_changed(data):
            print(f"Page changed to: {data.index}")

        carousel = FletCarouselSlider(
            items=items,
            height=350,
            auto_play=True,
            auto_play_animation=ft.Animation(800, ft.AnimationCurve.EASE_IN_OUT),
            enlarge_center_page=True,
            enlarge_strategy=CenterPageEnlargeStrategy.SCALE,
            on_page_changed=on_page_changed,
        )
        ```
    """

    # FletCarouselSlider specific properties
    items: List[ft.Control] = field(default_factory=list)
    """
    List of widgets to be displayed in the carousel.
    """

    aspect_ratio: Optional[ft.Number] = 16 / 9
    """
    Aspect ratio is used if no height has been declared.
    Defaults to 16/9.
    """

    viewport_fraction: Optional[ft.Number] = 0.8
    """
    The fraction of the viewport that each page should occupy.
    Defaults to 0.8.
    """

    initial_page: Optional[int] = 0
    """
    The initial page to show when first creating the CarouselSlider.
    """

    enable_infinite_scroll: Optional[bool] = True
    """
    Determines if carousel should loop infinitely or be limited to item length.
    """

    animate_to_closest: Optional[bool] = True
    """
    Determines if carousel should loop to the closest occurrence of requested page.
    """

    reverse: Optional[bool] = False
    """
    Reverse the order of items if set to true.
    """

    auto_play: Optional[bool] = False
    """
    Enables auto play, sliding one page at a time.
    """

    auto_play_interval: Optional[int] = 4000
    """
    Sets Duration to determine the frequency of slides when auto play is enabled.
    Value in milliseconds. Defaults to 4000ms (4 seconds).
    """

    auto_play_animation: Optional[ft.AnimationValue] = None
    """
    The animation configuration for auto play transitions.
    Can be:
    - bool: True to enable with default settings, False to disable
    - int: Duration in milliseconds (e.g., 800)
    - Animation: Full animation object with duration and curve

    Examples:
    - auto_play_animation=True  # Default animation
    - auto_play_animation=500  # 500ms duration with default curve
    - auto_play_animation=ft.Animation(800, ft.AnimationCurve.EASE_IN_OUT)
    """

    enlarge_center_page: Optional[bool] = False
    """
    Determines if current page should be larger than the side images,
    creating a feeling of depth in the carousel.
    """

    enlarge_factor: Optional[ft.Number] = 0.3
    """
    How much the pages next to the center page will be scaled down.
    If enlarge_center_page is false, this property has no effect.
    Defaults to 0.3.
    """

    enlarge_strategy: Optional[CenterPageEnlargeStrategy] = CenterPageEnlargeStrategy.SCALE
    """
    Use enlarge_strategy to determine which method to enlarge the center page.
    """

    page_snapping: Optional[bool] = True
    """
    Set to false to disable page snapping, useful for custom scroll behavior.
    """

    scroll_direction: Optional[ScrollDirection] = ScrollDirection.HORIZONTAL
    """
    The axis along which the page view scrolls.
    """

    pause_auto_play_on_touch: Optional[bool] = True
    """
    If true, the auto play function will be paused when user is interacting with
    the carousel, and will be resumed when user finish interacting.
    """

    pause_auto_play_on_manual_navigate: Optional[bool] = True
    """
    If true, the auto play function will be paused when user is calling
    controller's next_page or previous_page or animate_to_page method.
    """

    pause_auto_play_in_finite_scroll: Optional[bool] = False
    """
    If enable_infinite_scroll is false, and auto_play is true, this option
    decides if the carousel should go to the first item when it reaches the last item.
    """

    disable_center: Optional[bool] = False
    """
    Whether or not to disable the Center widget for each slide.
    """

    pad_ends: Optional[bool] = True
    """
    Whether to add padding to both ends of the list.
    """

    clip_behavior: Optional[ft.ClipBehavior] = ft.ClipBehavior.HARD_EDGE
    """
    The clip behavior for the carousel.
    """

    enable_scroll_events: Optional[bool] = False
    """
    Whether to enable scroll events. Disabled by default to avoid event spam.
    When enabled, on_scrolled events will be triggered during scrolling.
    """

    on_page_changed: Optional[ft.ControlEventHandler["FletCarouselSlider"]] = None
    """
    Called whenever the page in the center of the viewport changes.

    Args:
        e (ControlEvent): Event object with data containing:
            - index (int): The new page index
            - reason (str): The reason for the change ("controller", "manual", "timed")

    Example:
        ```python
        def on_page_changed(e):
            data = json.loads(e.data)
            print(f"Page changed to: {data['index']}, reason: {data['reason']}")

        carousel.on_page_changed = on_page_changed
        ```
    """

    on_scrolled: Optional[ft.ControlEventHandler["FletCarouselSlider"]] = None
    """
    Called whenever the carousel is scrolled (only if enable_scroll_events=True).

    Args:
        e (ControlEvent): Event object with data containing:
            - position (float): Raw position value from carousel_slider package

    Example:
        ```python
        def on_scrolled(e):
            data = json.loads(e.data)
            print(f"Scrolled to position: {data['position']}")

        carousel.on_scrolled = on_scrolled
        ```

    Note:
        Handler is only called when position is not null (Flutter may send null values).
    """

    def before_update(self):
        super().before_update()
        # Serialize enum values
        if self.enlarge_strategy is not None:
            self._internals["enlarge_strategy"] = self.enlarge_strategy.value
        if self.scroll_direction is not None:
            self._internals["scroll_direction"] = self.scroll_direction.value

    # Controller methods
    async def next_page(self, animation: Optional[ft.AnimationValue] = None):
        """
        Animate to the next page.

        Args:
            animation: Animation configuration. Can be:
                - None: Use default animation (300ms, linear)
                - bool: True for default, False for no animation
                - int: Duration in milliseconds with default curve
                - Animation: Full animation object with duration and curve

        Examples:
            ```python
            await carousel.next_page()  # Default animation
            await carousel.next_page(500)  # 500ms with default curve
            await carousel.next_page(ft.Animation(800, ft.AnimationCurve.EASE_IN_OUT))
            ```
        """
        duration, curve = self._parse_animation(animation)
        await self._invoke_method(
            "next_page",
            {"duration": str(duration), "curve": curve},
        )

    async def previous_page(self, animation: Optional[ft.AnimationValue] = None):
        """
        Animate to the previous page.

        Args:
            animation: Animation configuration. Can be:
                - None: Use default animation (300ms, linear)
                - bool: True for default, False for no animation
                - int: Duration in milliseconds with default curve
                - Animation: Full animation object with duration and curve

        Examples:
            ```python
            await carousel.previous_page()  # Default animation
            await carousel.previous_page(500)  # 500ms with default curve
            await carousel.previous_page(ft.Animation(800, ft.AnimationCurve.EASE_IN_OUT))
            ```
        """
        duration, curve = self._parse_animation(animation)
        await self._invoke_method(
            "previous_page",
            {"duration": str(duration), "curve": curve},
        )

    async def jump_to_page(self, page: int):
        """
        Jump to the given page without animation.

        Args:
            page: The page index to jump to
        """
        await self._invoke_method("jump_to_page", {"page": str(page)})

    async def animate_to_page(self, page: int, animation: Optional[ft.AnimationValue] = None):
        """
        Animate to the given page.

        Args:
            page: The page index to animate to
            animation: Animation configuration. Can be:
                - None: Use default animation (300ms, linear)
                - bool: True for default, False for no animation
                - int: Duration in milliseconds with default curve
                - Animation: Full animation object with duration and curve

        Examples:
            ```python
            await carousel.animate_to_page(2)  # Default animation
            await carousel.animate_to_page(2, 500)  # 500ms with default curve
            await carousel.animate_to_page(2, ft.Animation(800, ft.AnimationCurve.EASE_IN_OUT))
            ```
        """
        duration, curve = self._parse_animation(animation)
        await self._invoke_method(
            "animate_to_page",
            {"page": str(page), "duration": str(duration), "curve": curve},
        )

    async def get_current_page(self) -> int:
        """
        Get the current page index.

        Returns:
            The current page index as an integer
        """
        result = await self._invoke_method("get_current_page", {})
        return int(result) if result else 0

    async def start_auto_play(self):
        """
        Start auto play if it's currently stopped.
        """
        await self._invoke_method("start_auto_play", {})

    async def stop_auto_play(self):
        """
        Stop auto play if it's currently running.
        """
        await self._invoke_method("stop_auto_play", {})

    def _parse_animation(self, animation: Optional[ft.AnimationValue]) -> tuple:
        """Parse animation value into duration and curve."""
        duration = 300
        curve = "linear"

        if animation is None:
            pass  # Use defaults
        elif isinstance(animation, bool):
            if not animation:
                duration = 0  # No animation
        elif isinstance(animation, int):
            duration = animation
        elif hasattr(animation, "duration") and hasattr(animation, "curve"):
            duration = animation.duration or 300
            if hasattr(animation.curve, "value"):
                curve = animation.curve.value
            elif animation.curve:
                curve = str(animation.curve)

        return duration, curve
