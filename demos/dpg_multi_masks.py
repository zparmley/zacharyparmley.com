import itertools

import dearpygui.dearpygui as dpg

from AppKit import (
    NSApplication,
    NSWindowStyleMaskBorderless,
    NSWindowStyleMaskClosable,
    NSWindowStyleMaskDocModalWindow,
    NSWindowStyleMaskFullScreen,
    NSWindowStyleMaskFullSizeContentView,
    NSWindowStyleMaskHUDWindow,
    NSWindowStyleMaskMiniaturizable,
    NSWindowStyleMaskNonactivatingPanel,
    NSWindowStyleMaskResizable,
    NSWindowStyleMaskTexturedBackground,
    NSWindowStyleMaskTitled,
    NSWindowStyleMaskUnifiedTitleAndToolbar,
    NSWindowStyleMaskUtilityWindow,
)

MASKS: list[int] = [
    NSWindowStyleMaskBorderless,
    NSWindowStyleMaskClosable,
    NSWindowStyleMaskDocModalWindow,
    NSWindowStyleMaskFullScreen,
    NSWindowStyleMaskFullSizeContentView,
    NSWindowStyleMaskHUDWindow,
    NSWindowStyleMaskMiniaturizable,
    NSWindowStyleMaskNonactivatingPanel,
    NSWindowStyleMaskResizable,
    NSWindowStyleMaskTexturedBackground,
    NSWindowStyleMaskTitled,
    NSWindowStyleMaskUnifiedTitleAndToolbar,
    NSWindowStyleMaskUtilityWindow,
]

MASK_NAMES: list[str] = [
    'NSWindowStyleMaskBorderless',
    'NSWindowStyleMaskClosable',
    'NSWindowStyleMaskDocModalWindow',
    'NSWindowStyleMaskFullScreen',
    'NSWindowStyleMaskFullSizeContentView',
    'NSWindowStyleMaskHUDWindow',
    'NSWindowStyleMaskMiniaturizable',
    'NSWindowStyleMaskNonactivatingPanel',
    'NSWindowStyleMaskResizable',
    'NSWindowStyleMaskTexturedBackground',
    'NSWindowStyleMaskTitled',
    'NSWindowStyleMaskUnifiedTitleAndToolbar',
    'NSWindowStyleMaskUtilityWindow',
]

MASK_QUEUE: list[int] = []

def set_current_window_style_mask(mask: int) -> bool:
    application = NSApplication.sharedApplication()
    current_window = application.keyWindow()
    if current_window:
        current_window.setStyleMask_(mask)
        return True
    return False


def cb_change_mask(sender: str | int, app_data, user_data: tuple[str, int]):
    mask_name, mask = user_data
    print(mask_name, mask)
    MASK_QUEUE.append(mask)


dpg.create_context()
dpg.create_viewport(title='Standard DPG', width=800, height=600)
dpg.setup_dearpygui()

with dpg.window(tag='window'):
    with dpg.menu_bar():
        with dpg.menu(label='File'):
            dpg.add_menu_item(label='Exit', callback=dpg.stop_dearpygui)

    for batch in itertools.batched(zip(MASK_NAMES, MASKS), n=3):
        with dpg.group(horizontal=True):
            for mask_name, mask in batch:
                dpg.add_button(label=mask_name, user_data=(mask_name, mask), callback=cb_change_mask)


dpg.set_primary_window('window', True)
dpg.show_viewport()
while dpg.is_dearpygui_running():
    if MASK_QUEUE:
        mask = MASK_QUEUE.pop()
        did_set = set_current_window_style_mask(mask)
        print(did_set)
    dpg.render_dearpygui_frame()
dpg.destroy_context()
