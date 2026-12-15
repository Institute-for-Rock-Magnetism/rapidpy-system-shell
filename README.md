# RapidPy System Shell

> Part of [RAPID](https://github.com/Institute-for-Rock-Magnetism/RAPID), the IRM 2G SQUID magnetometer software. This repository is pinned in RAPID at `RapidPy/system_shell`; build, install and test it from a RAPID checkout ([module repositories](https://github.com/Institute-for-Rock-Magnetism/RAPID/blob/main/docs/MODULE_REPOS.md)). It has its own version and releases. License: GPL-3.0.

Lightweight launcher that opens converted subsystem apps from one panel.

## Run

```bash
cd RapidPy/system_shell
python -m pip install -r requirements.txt
python main.py
```

## Windows Build

```bat
cd RapidPy\system_shell
build_windows.bat
```

In the Windows pilot, panels run from the same build as System Shell. Their
working directory is the station data folder, normally `%LOCALAPPDATA%\RAPID`.
Set `RAPID_STATION_DATA_DIR` to use another folder.

## Purpose

- Gives operators a single entry point while migration is in progress.
- Bridges standalone subsystem apps toward final integrated automation control.
