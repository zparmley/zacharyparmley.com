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
