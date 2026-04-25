# overlay_test.py

import time
from visual.overlay_engine import OverlayEngine

overlay = OverlayEngine()

overlay.show()
overlay.root.after(3000, overlay.hide)
overlay.root.after(5000, overlay.root.destroy)

overlay.run()