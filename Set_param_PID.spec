# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['Set_param_PID.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Users\\Admin\\Documents\\GIT\\Sripts\\mavlink\\pymavlink_param_set\\.venv\\Lib\\site-packages\\pymavlink\\message_definitions', 'message_definitions')],
    hiddenimports=['pymavlink.dialects.v20.all', 'pymavlink.dialects.v20.ardupilotmega'],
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
    name='Set_param_PID',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
