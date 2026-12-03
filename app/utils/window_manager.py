from PySide6.QtWidgets import QMainWindow
from PySide6.QtCore import QTimer


class WindowManager:

    def __init__(self, window: QMainWindow):
        self.window = window

    def hide_window(self):
        """Nasconde la finestra principale."""
        self.window.showMinimized()

    def show_window(self):
        """Riporta la finestra in primo piano."""
        self.window.showNormal()
        self.window.raise_()
        self.window.activateWindow()

    def hide_then(self, callback, delay=500):
        """
        Nasconde la finestra ed esegue callback dopo alcuni ms.
        """
        self.hide_window()
        QTimer.singleShot(delay, callback)