import itertools

import dearpygui.dearpygui as dpg
from AppKit import NSCursor


CURSORS = [
    'arrowCursor', 'IBeamCursor', 'crosshairCursor', 'closedHandCursor',
    'openHandCursor', 'pointingHandCursor', 'resizeLeftCursor',
    'resizeRightCursor', 'resizeLeftRightCursor', 'resizeUpCursor',
    'resizeDownCursor', 'resizeUpDownCursor', 'disappearingItemCursor',
    'IBeamCursorForVerticalLayout', 'operationNotAllowedCursor',
    'dragLinkCursor', 'dragCopyCursor', 'contextualMenuCursor',
]

dpg.create_context()
dpg.create_viewport(title='Cursor Demo', width=550, height=675)

with dpg.window(tag='window'):
    for batch in itertools.batched(CURSORS, n=4):
        with dpg.group(horizontal=True):
            for cursor in batch:
                with dpg.child_window(width=125, height=125, tag=cursor):
                    dpg.add_text(cursor)

dpg.set_primary_window('window', True)
dpg.setup_dearpygui()
dpg.show_viewport()
while dpg.is_dearpygui_running():
    dpg.render_dearpygui_frame()
    for cursor in CURSORS:
        if dpg.is_item_hovered(cursor):
            getattr(NSCursor, cursor)().push()

dpg.destroy_context()
