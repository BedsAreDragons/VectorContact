import os
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineSettings
from PySide6.QtCore import QUrl
import time

os.environ["QTWEBENGINE_DISABLE_SANDBOX"] = "1"

fixes_file = os.path.join(os.path.dirname(__file__), "fixes.txt")

points = []
with open(fixes_file, "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        # Split by whitespace
        parts = line.split()

        if len(parts) < 3:
            print("Skipping malformed line:", line)
            continue

        # Take first 3 items as name, lat, lon
        name, lat_str, lon_str = parts[:3]

        points.append({
            "name": name,
            "lat": lat_str,
            "lon": lon_str
        })


# Optional: write points as JS array to include in HTML
with open("points.js", "w") as f:
    f.write("const points = [\n")
    for p in points:
        f.write(f'    {{name: "{p["name"]}", lat: "{p["lat"]}", lon: "{p["lon"]}"}},\n')
    f.write("];\n")


time.sleep(1)
class MapWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Map")
        self.resize(1000, 700)

        self.view = QWebEngineView()

        # 🔑 Resolve ./index.html relative to THIS file
        base_dir = os.path.dirname(os.path.abspath(__file__))
        html_path = os.path.join(base_dir, "index.html")

        # Allow local → remote (Leaflet tiles, CDN)
        self.view.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessRemoteUrls, True
        )
        self.view.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessFileUrls, True
        )

        self.view.setUrl(QUrl.fromLocalFile(html_path))
        self.setCentralWidget(self.view)


time.sleep(1)
app = QApplication(sys.argv)
window = MapWindow()
window.show()
sys.exit(app.exec())
