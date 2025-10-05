from PySide6 import QtWidgets
from PySide6 import QtCore

class CustomLineEdite(QtWidgets.QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.__onKeyEnterPressed = None
    
    def keyReleaseEvent(self, event):
        if event.key() == QtCore.Qt.Key_Return:
            # self.parent().parent().parent().parent().moveToNext()
            self.__onKeyEnterPressed()

    @property
    def onKeyEnterPressed(self):
        return self.__onKeyEnterPressed
    
    @onKeyEnterPressed.setter
    def onKeyEnterPressed(self, func):
        self.__onKeyEnterPressed = func
