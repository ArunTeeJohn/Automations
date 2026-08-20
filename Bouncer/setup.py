import os
import sys
from setuptools import setup

# --- HOTFIX FOR PY2APP ZLIB BUG ---
import zlib
if not hasattr(zlib, '__file__'):
    # Point it to a harmless existing file (this setup.py file) 
    # so py2app has a valid file path to copy without crashing.
    zlib.__file__ = os.path.abspath(__file__)
# ----------------------------------

APP = ['bouncer.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': False,
    'plist': {
        'LSUIElement': True,  # This makes the app run silently in the background (no Dock icon)
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
