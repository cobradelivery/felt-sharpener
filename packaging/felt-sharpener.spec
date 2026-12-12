# PyInstaller spec: builds Felt Sharpener as one self-contained executable.
# Build with packaging/build.sh (macOS / Linux) or packaging\build.bat (Windows).
import os

ROOT = os.path.abspath(os.path.join(SPECPATH, ".."))  # noqa: F821 — SPECPATH is set by PyInstaller

# The game is served from <bundle>/web, mirroring the repo layout, so nothing but the game is exposed.
datas = [
    (os.path.join(ROOT, "index.html"), "web"),
    (os.path.join(ROOT, "css"), "web/css"),
    (os.path.join(ROOT, "js"), "web/js"),
    (os.path.join(ROOT, "server", "coach_prompt.md"), "web/server"),
]

a = Analysis(  # noqa: F821
    [os.path.join(ROOT, "server", "harness.py")],
    pathex=[],
    datas=datas,
    hiddenimports=[],
    excludes=["tkinter", "unittest", "pydoc", "test"],
    noarchive=False,
)
pyz = PYZ(a.pure)  # noqa: F821

exe = EXE(  # noqa: F821
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="FeltSharpener",
    debug=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=True,  # the window shows the address and closing it stops the game server
)
