import enum

from AppKit import (
    NSEvent,
    NSEventModifierFlagOption,
    NSEventModifierFlagControl,
    NSEventModifierFlagCommand,
    NSEventModifierFlagShift,
    NSEventModifierFlagFunction,
)
import dearpygui.dearpygui as dpg


class ModKey(enum.IntEnum):
    COMMAND = NSEventModifierFlagCommand
    CONTROL = NSEventModifierFlagControl
    OPTION = NSEventModifierFlagOption
    SHIFT = NSEventModifierFlagShift
    FUNCTION = NSEventModifierFlagFunction

    def pressed(self) -> bool:
        return (NSEvent.modifierFlags() & self) == self


dpg.create_context()

def cb_key_press():
    modifiers = [member.name for member in ModKey if member.pressed()]
    dpg.set_value('console', '+'.join(modifiers))

with dpg.handler_registry():
    dpg.add_key_press_handler(callback=cb_key_press)

with dpg.window(width=500, height=300):
    dpg.add_text('Press modifier keys')
    dpg.add_text('', tag='console')

dpg.create_viewport(title='Custom Title', width=800, height=600)
dpg.setup_dearpygui()
dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
