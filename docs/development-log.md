
# Development Log

This document records the development process of Debinux.

---

## Environment Setup

Here we establish development environment to create custom linux distribution. 

Here is the link for [QEMU documentaion](https://www.qemu.org/docs/master/index.html)
However its quite hard to navigate in this documentation so took help from [this](https://dev.to/sebos/running-linux-in-qemu-how-to-build-a-vm-from-an-iso-4c7o#running-linux-in-qemu-for-testing-on-ibm-powerpc-or-x86) blog.

### Commands
- qemu-img create -f qcow2 debian-dev.qcow2 35G
- qemu-system-x86_64 \
  -m 4G \
  -smp 2 \
  -boot d \
  -cdrom /Users/bhupi/apps/debian-13.8.0-amd64-DVD-1.iso \
  -drive file=/Users/bhupi/assessment/vm/debian-dev.qcow2,format=qcow2,if=virtio \
  -netdev user,id=net0,hostfwd=tcp::2222-:22 \
  -device e1000,netdev=net0 \
  -display default,show-cursor=on
 
After installing use following cmd to boot Debian
- qemu-system-x86_64 \
  -m 4G \
  -smp 2 \
  -boot c \
  -drive file=/Users/bhupi/assessment/vm/debian-dev.qcow2,format=qcow2,if=virtio \
  -netdev user,id=net0,hostfwd=tcp::2222-:22 \
  -device e1000,netdev=net0 \
  -display default,show-cursor=on

The Debian screen does not resize with the window resize in mac. To solve it replace: display default,show-cursor=on with -display cocoa,zoom-to-fit=on,show-cursor=on
Then further change the size and scale on sway.

---

## Installations
Now comes lot of reading part. Some of documentations to go through:- 
- [Wayland architecture](https://wayland.freedesktop.org/architecture.html?utm_source=chatgpt.com)
- Sway is build on [wlroots](https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/README.md?ref_type=heads) and we need to configure it for debian. So read some more documentations for it.
 - [Sway](https://github.com/swaywm/sway/wiki)


## GTK application
I have decided to use GTK binding of python called PyGObject. Just implemented some basic detection for applications on desktop. And read a lot of documentation.
Documentation here is better structured.
- [PyGObject](https://pygobject.gnome.org/getting_started.html)
- [application-storage](https://specifications.freedesktop.org/desktop-entry/latest/)
- [Gnome-Developer-Documentation](https://developer.gnome.org/documentation/tutorials/application.html)
- [Gio and other modules](https://api.pygobject.gnome.org/Gio-2.0/index.html)


