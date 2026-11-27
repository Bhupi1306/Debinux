import gi

gi.require_version("Gio","2.0")

from gi.repository import Gio

def app_list():
	all_apps = Gio.AppInfo.get_all()
	applications = []
	for app in Gio.AppInfo.get_all():
		if app.should_show():
			applications.append(app)
	return applications 
