from pathlib import Path
import webview

html_path = Path(__file__).with_name("index.html").resolve().as_uri()
webview.create_window("Weather Minimal", html_path, width=560, height=740)
webview.start()
