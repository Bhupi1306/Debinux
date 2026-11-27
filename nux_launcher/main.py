import gi
gi.require_version("Gtk","4.0")

from gi.repository import Gtk


import helper

class NuxLauncher(Gtk.Application):
	
	def __init__(self):
		super().__init__(application_id="com.nux.launcher")	

	def do_activate(self):
		window = Gtk.ApplicationWindow(application=self,title="nux")


		#app list box
		app_list_box = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE, show_separators=True)

		#add application name to list
	
		application_list = helper.app_list()
		for application in application_list:
			label = Gtk.Label(label=application.get_name())
			app_list_box.append(label)
	
		# Making a scrollable window
		scroll = Gtk.ScrolledWindow()
		scroll.set_child(app_list_box)
		
		window.set_child(scroll)
		window.present()

if __name__ == "__main__":
	app = NuxLauncher()
	app.run()
