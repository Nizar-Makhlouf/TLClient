from PySide6.QtWidgets import QWidget, QApplication
from .ui_authView import Ui_AuthView

class AuthView(Ui_AuthView):
    def __init__(self, parent):
        super().__init__(parent)
        self.setupUi(self)


def main():
    app = QApplication()
    w = AuthView()
    w.show()
    app.exec()

if __name__ == "__main__":
    main()
