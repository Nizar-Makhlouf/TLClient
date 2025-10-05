import sys
from PySide6.QtWidgets import QApplication, QWidget
from ui.mainWindow import MainWindow
def main():
    app = QApplication()
    wind = MainWindow()
    wind.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()