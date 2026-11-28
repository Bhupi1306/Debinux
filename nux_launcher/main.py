from ctypes import CDLL
CDLL('libgtk4-layer-shell.so.0')

import gi
gi.require_version("Gtk","4.0")
gi.require_version('Gtk4LayerShell','1.0')

from gi.repository import Gtk, Gio
from gi.repository import Gtk4LayerShell as LayerShell

from pathlib import Path


import helper

class NuxLauncher(Gtk.Application):
	
	def __init__(self):
		super().__init__(application_id="com.nux.launcher")	

	def do_activate(self):
		window = Gtk.ApplicationWindow(application=self,title="nux")
		window.set_decorated(False)

		#implemented LayerShell
		LayerShell.init_for_window(window)
		LayerShell.set_layer(window, LayerShell.Layer.OVERLAY)
		LayerShell.set_keyboard_mode(window, LayerShell.KeyboardMode.EXCLUSIVE)
			
		# Expanding the layerShell
		LayerShell.set_anchor(window, LayerShell.Edge.TOP, True)
		LayerShell.set_anchor(window, LayerShell.Edge.BOTTOM, True)
		LayerShell.set_anchor(window, LayerShell.Edge.LEFT, True)
		LayerShell.set_anchor(window, LayerShell.Edge.RIGHT, True)

		# Load Css File
		path= Path(__file__).parent/"style.css"
		css_provider = Gtk.CssProvider()
		css_provider.load_from_file(Gio.File.new_for_path(str(path)))
		Gtk.StyleContext.add_provider_for_display(
			window.get_display(),
			css_provider,
			Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
		)


		# Search Bar
		main_box=Gtk.Box(spacing=6,orientation=Gtk.Orientation.VERTICAL)	
		main_box.set_hexpand(False)
		main_box.set_vexpand(False)
		main_box.set_halign(Gtk.Align.CENTER)
		main_box.set_valign(Gtk.Align.CENTER)

		main_box.set_size_request(450, 350)
		search_box = Gtk.SearchEntry(placeholder_text="Search app")
		main_box.append(search_box)



		#app list box
		app_list_box = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE)

		#add application name to list
	
		application_list = helper.app_list()
		for application in application_list:
			label = Gtk.Label(label=application.get_name())
			label.set_halign(Gtk.Align.START)
			app_list_row = Gtk.ListBoxRow()
			app_list_row.set_child(label)
			app_list_row.app_info = application
			app_list_row.app_name = application.get_name()
			app_list_box.append(app_list_row)		
			app_list_box.add_css_class("app_list")

		#Running the app on click
		def on_row_activated(app_list_box,app_list_row):
			app_list_row.app_info.launch([],None)
			window.close()

		def app_search_filter(app_list_row):
			search_text = search_box.get_text().lower()
			app_name = app_list_row.app_name.lower()
			return search_text in app_name

		def change_on_search(entry):
			app_list_box.invalidate_filter()

		def on_key_pressed(controller, keyval, keycode, state):
			#Check for esc
			if keyval == 112 and state & 8:
				window.close()
				return True
			if keyval == 65307:
				window.close()
				return True	
			return False 
		
		def on_click_outside(gesture, n_press, x,y):
			window.close()

		app_list_box.set_filter_func(app_search_filter)	
		search_box.connect("search-changed", change_on_search)

		# Making the main box as overlay for background widget
		overlay = Gtk.Overlay()
		
		background = Gtk.Box()
		background.set_hexpand(True)
		background.set_vexpand(True)
		overlay.set_child(background)
		overlay.add_overlay(main_box)
		
	
		#binding the key for exit
		controller = Gtk.EventControllerKey()

		# Catch the key press before search button
		controller.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
		controller.connect("key_pressed", on_key_pressed)				
		window.add_controller(controller)
		
		# Handle click outside
		click_control = Gtk.GestureClick()
		click_control.connect("pressed", on_click_outside)
		window.add_controller(click_control)

		app_list_box.connect("row-activated", on_row_activated)

		# Making a scrollable window
		scroll = Gtk.ScrolledWindow()
		scroll.set_child(app_list_box)
		scroll.set_vexpand(True)	
		main_box.append(scroll)

		# CSS link
		background.add_css_class("background")
		search_box.add_css_class("search_box")
		main_box.add_css_class("main_box")
		app_list_box.add_css_class("app_list")

		window.set_child(overlay)
		window.set_default_size(600,500)
		window.present()

if __name__ == "__main__":
		
	app = NuxLauncher()
	app.run()
