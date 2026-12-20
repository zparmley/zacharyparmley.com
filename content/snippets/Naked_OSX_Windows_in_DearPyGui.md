---
title: Naked OSX Windows with Dear PyGui
date: 2026-07-28
summary: Removing the window dressing on OSX
tags:
 - python
 - dearpygui
 - appkit
 - cocoa
 - pyobjc
---

## Dear PyGui and Window Dressing

I've written about [Dear PyGui](https://dearpygui.readthedocs.io/en/latest/) before - it's a python GUI library built on top of [DearImGUI](https://github.com/ocornut/imgui) and I like it a lot.

On OSX, Dear PyGui apps get the standard window decoration you'd expect - Curved corners, round red/yellow/green toggles, etc:

```python
import dearpygui.dearpygui as dpg

dpg.create_context()
dpg.create_viewport(title='Standard DPG', width=800, height=600)
dpg.setup_dearpygui()

with dpg.window(tag='window'):
    with dpg.menu_bar():
        with dpg.menu(label='File'):
            dpg.add_menu_item(label='Exit', callback=dpg.stop_dearpygui)

dpg.set_primary_window('window', True)
dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
```

![A basic Dear PyGui window]({static}/images/dpg_std_window.png)

## Removing the Decorations

Sometimes I prefer a raw, classic looking window.  Hard edges.  No resize/minimize buttons.  Just my app.  AppKit helpfully makes it pretty easy to remove the styling on a 'current window' with something like the following:

```python
from AppKit import (
    NSApplication,
    NSWindowStyleMaskBorderless,
)

def remove_window_dressing():
    application = NSApplication.sharedApplication()
    current_window = application.keyWindow()
    if current_window:
        current_window.setStyleMask_(NSWindowStyleMaskBorderless)
```

The above code is pretty simple and it's easy to see what's going on.  Integrating with Dear PyGui however does increase the complexity a bit.  For starters, we'll need DPG to be in it's rendering loop to successfully invoke `remove_window_dressing`.  See the following example and note how instead of `dpg.start_dearpygui()` we instead check `while dpg.is_dearpygui_running()` and call `dpg.render_dearpygui_frame()` within that while loop.


```python
import dearpygui.dearpygui as dpg

from AppKit import (
    NSApplication,
    NSWindowStyleMaskBorderless,
)

def remove_window_dressing():
    application = NSApplication.sharedApplication()
    current_window = application.keyWindow()
    if current_window:
        current_window.setStyleMask_(NSWindowStyleMaskBorderless)

dpg.create_context()
dpg.create_viewport(title='Standard DPG', width=800, height=600)
dpg.setup_dearpygui()

with dpg.window(tag='window'):
    with dpg.menu_bar():
        with dpg.menu(label='File'):
            dpg.add_menu_item(label='Exit', callback=dpg.stop_dearpygui)

dpg.set_primary_window('window', True)
dpg.show_viewport()

while dpg.is_dearpygui_running():
    if dpg.get_frame_count() == 1:
        remove_window_dressing()
    dpg.render_dearpygui_frame()

dpg.destroy_context()
```

![A border-less Dear PyGui window]({static}/images/dpg_borderless_window.png)

Just a bit of added complication - but look at the results!  A bold, naked window with no distractions.  Of course you've no way to move or re-size that window now - so maybe we should add a few more features.

## Handling a Dragged Mouse

Dear PyGui conveniently gives us several mouse event hooks - `mouse_click_handler`, `mouse_drag_handler` and `mouse_release_handler` - and we're going to use all three.

The approach below checks the mouse position on every `mouse_click`.  If within certain boundaries, a `drag_mode` is set.  `drag_mode` is always cleared on `mouse_release`.  During `mouse_drag` events, `drag_mode` is checked and, if set, the window is either moved or re-sized.  In the demo code, `drag_mode` is set to `MOVE` when the mouse is within the menu bar and `RESIZE` when it's in the lower-right corner.

```python
import dearpygui.dearpygui as dpg

from AppKit import (
    NSApplication,
    NSWindowStyleMaskBorderless,
)

drag_mode: str | None = None
drag_start_size: list[int] = []

def remove_window_dressing():
    application = NSApplication.sharedApplication()
    current_window = application.keyWindow()
    if current_window:
        current_window.setStyleMask_(NSWindowStyleMaskBorderless)

def _mouse_over_menu_bar() -> bool:
    viewport_width = dpg.get_viewport_width()
    # Menu height is based on theme values + font size
    # 20 works for the default, but you might need to adjust if you're changing fonts/themes
    menu_height = 20
    mouse_x, mouse_y = dpg.get_mouse_pos(local=False)
    if (
        0 <= mouse_x <= viewport_width
        and
        0 <= mouse_y <= menu_height
    ):
        return True
    return False

def _mouse_over_lower_right() -> bool:
    viewport_width = dpg.get_viewport_width()
    viewport_height = dpg.get_viewport_height()
    # Size of the box to check
    tolerance = 20
    mouse_x, mouse_y = dpg.get_mouse_pos(local=False)
    if (
        viewport_width - tolerance <= mouse_x <= viewport_width
        and
        viewport_height - tolerance <= mouse_y <= viewport_height
    ):
        return True
    return False

def cb_mouse_click():
    global drag_mode
    if _mouse_over_menu_bar():
        drag_mode = 'MOVE'
    elif _mouse_over_lower_right():
        drag_start_size.clear()
        drag_start_size.extend((dpg.get_viewport_width(), dpg.get_viewport_height()))
        drag_mode = 'RESIZE'

def cb_mouse_release():
    global drag_mode
    drag_mode = None
    drag_start_size.clear()

def cb_mouse_drag(_: int | str, coordinates: list[int]):
    if drag_mode == 'MOVE':
        _, offset_x, offset_y = coordinates
        viewport_position = dpg.get_viewport_pos()
        updated_position = [
            viewport_position[0] + offset_x,
            viewport_position[1] + offset_y,
        ]
        dpg.set_viewport_pos(updated_position)
    elif drag_mode == 'RESIZE':
        if not drag_start_size:
            return
        _, offset_x, offset_y = coordinates
        min_width, min_height = 300, 200
        dpg.set_viewport_width(max(drag_start_size[0] + offset_x, min_width))
        dpg.set_viewport_height(max(drag_start_size[1] + offset_y, min_height))

dpg.create_context()
dpg.create_viewport(title='Standard DPG', width=800, height=600)
dpg.setup_dearpygui()

with dpg.handler_registry():
    dpg.add_mouse_click_handler(callback=cb_mouse_click)
    dpg.add_mouse_drag_handler(callback=cb_mouse_drag)
    dpg.add_mouse_release_handler(callback=cb_mouse_release)

with dpg.window(tag='window'):
    with dpg.menu_bar():
        with dpg.menu(label='File'):
            dpg.add_menu_item(label='Exit', callback=dpg.stop_dearpygui)

dpg.set_primary_window('window', True)
dpg.show_viewport()
while dpg.is_dearpygui_running():
    if dpg.get_frame_count() == 1:
        remove_window_dressing()
    dpg.render_dearpygui_frame()
dpg.destroy_context()
```

If you run the above code, you may notice it can be difficult to tell if you're in the right spot to move or re-size the window.  There's no _indicator_. I like to use the mouse-pointer trick I wrote about in [OSX Native Tricks with DearPyGui](/osx-native-tricks-with-dearpygui.html) to give a visual indication when the mouse is in the `click` or `resize` zone.