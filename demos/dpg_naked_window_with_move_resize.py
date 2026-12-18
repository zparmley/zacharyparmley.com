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
