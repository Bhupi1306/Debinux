import gi
gi.require_version("Gtk","4.0")

from gi.repository import Gtk


import helper

class NuxLauncher(Gtk.Application):
	
	def __init__(self):
		super().__init__(application_id="com.nux.launcher")	

	def do_activate(self):
		window = Gtk.ApplicationWindow(application=self,title="nux")


		# Search Bar
		main_box=Gtk.Box(spacing=6,orientation=Gtk.Orientation.VERTICAL)	
		search_box = Gtk.SearchEntry(placeholder_text="Search app")
		main_box.append(search_box)





		#app list box
		app_list_box = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE, show_separators=True)

		#add application name to list
	
		application_list = helper.app_list()
		for application in application_list:
			label = Gtk.Label(label=application.get_name())
			app_list_row = Gtk.ListBoxRow()
			app_list_row.set_child(label)
			app_list_row.app_info = application
			app_list_row.app_name = application.get_name()
			app_list_box.append(app_list_row)		
				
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

		app_list_box.set_filter_func(app_search_filter)	
		search_box.connect("search-changed", change_on_search)
		

		app_list_box.connect("row-activated", on_row_activated)

		# Making a scrollable window
		scroll = Gtk.ScrolledWindow()
		scroll.set_child(app_list_box)
		scroll.set_vexpand(True)	
		main_box.append(scroll)
	
		window.set_child(main_box)
		window.set_default_size(600,500)
		window.present()

if __name__ == "__main__":
	app = NuxLauncher()
	app.run()
