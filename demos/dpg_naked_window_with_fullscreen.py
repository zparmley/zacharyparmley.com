from collections.abc import Callable
import copy

import dearpygui.dearpygui as dpg

from AppKit import (
    NSApplication,
    NSWindowStyleMaskBorderless,
)

FUTURE_FRAME_QUEUE: list[tuple[int, Callable[[], None]]] = []

def run_in_future_frame(callable: Callable[[], None], frames: int = 1):
    FUTURE_FRAME_QUEUE.append((frames, callable))

def process_future_frame_queue():
    snapshot = copy.copy(FUTURE_FRAME_QUEUE)
    FUTURE_FRAME_QUEUE.clear()
    for frame, callable in snapshot:
        if frame:
            run_in_future_frame(callable, frame - 1)
        else:
            callable()

def remove_window_dressing():
    application = NSApplication.sharedApplication()
    current_window = application.keyWindow()
    if current_window:
        current_window.setStyleMask_(NSWindowStyleMaskBorderless)

run_in_future_frame(remove_window_dressing)

def cb_toggle_fullscreen():
    dpg.toggle_viewport_fullscreen()
    run_in_future_frame(remove_window_dressing)

dpg.create_context()
dpg.create_viewport(title='Standard DPG', width=800, height=600)
dpg.setup_dearpygui()

with dpg.window(tag='window'):
    with dpg.menu_bar():
        with dpg.menu(label='File'):
            dpg.add_menu_item(label='Exit', callback=dpg.stop_dearpygui)
        with dpg.menu(label='View'):
            dpg.add_menu_item(label='Toggle Fullscreen', callback=cb_toggle_fullscreen)

dpg.set_primary_window('window', True)
dpg.show_viewport()
while dpg.is_dearpygui_running():
    process_future_frame_queue()
    dpg.render_dearpygui_frame()
dpg.destroy_context()
