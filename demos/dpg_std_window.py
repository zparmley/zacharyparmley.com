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
