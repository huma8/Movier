# -*- mode: python ; coding: utf-8 -*-

import sys
from PySide6.QtCore import QLibraryInfo

# Determine platform-specific Qt plugin path
qt_plugins_path = QLibraryInfo.path(QLibraryInfo.PluginsPath)

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('intro.mp4', '.'),  # Include the default video file
        (qt_plugins_path, 'PySide6/Qt/plugins'),  # Include Qt plugins
    ],
    hiddenimports=[
        'PySide6.QtMultimedia',
        'PySide6.QtMultimediaWidgets',
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Movier',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Change to a valid icon path if you have one
)
