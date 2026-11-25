
# System Architecture

## 1. Overview

Debinux is built on Debian and uses a Wayland-based desktop architecture.


## 2. High-Level Architecture

```text
                  User
                   |
            Desktop Applications
                   |
             Wayland Protocol
                   |
             Sway Compositor
                   |
              wlroots
                   |
             Linux Kernel
                   |
             Hardware
```


## 3. Base Operating System

### Debian

The distribution uses Debian as its base operating system.

Responsibilities:
- Package management through APT and dpkg.
- System initialization and service management.
- Hardware and driver support.
- Filesystem management.
- User and permission management.

### Linux Kernel

The Linux kernel provides the interface between software and hardware.

Key responsibilities:
- Process scheduling.
- Memory management.
- Device management.
- Networking.
- Filesystem support.
- Input and display device interfaces.

### systemd

systemd manages system initialization and background services.

It is responsible for:
- Starting system services.
- Managing the user session.
- Service dependencies.
- Logging through journald.
- Power management.

## 4. Display Architecture

### Wayland

Wayland is the display protocol used by the desktop.

It defines communication between clients (applications) and the compositor.

### Sway

Sway acts as the Wayland compositor and window manager.

Responsibilities:
- Managing application windows.
- Handling keyboard and pointer input.
- Managing workspaces.
- Compositing application surfaces.
- Managing display outputs.
- Applying window layout rules.

### wlroots

wlroots provides reusable functionality for building Wayland compositors.

It handles lower-level compositor functionality and interactions with graphics and input subsystems.


## 5. Design Decisions

| Decision | Reason |
|---|---|
| QEMU | UTM uses QEMU in backend and other virtual machines did not support amd64 iso image on ARM64 architecture |
| Sway as compositor | Hyprland was not quite stable and sway prioritizes stability over flashy visuals |



## 6. References

- [Debian Documentation](https://www.debian.org/doc/)
- [Wayland Architecture](https://wayland.freedesktop.org/architecture.html)
- [Sway](https://github.com/swaywm/sway)
- [wlroots](https://gitlab.freedesktop.org/wlroots/wlroots)
