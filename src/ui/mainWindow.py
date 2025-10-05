from PySide6.QtWidgets import QMainWindow
from .ui_mainWindow import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.lineEditID.onKeyEnterPressed = self.moveToNext
        self.ui.lineEditPassWord.onKeyEnterPressed = self.moveToPrev
        # self.setupUi(self)
        # self.lineEditID.func = self.moveToNext
        # self.lineEditPassWord.func = self.moveToPrev
        # self.pushButton_2.clicked.connect(self.moveToPrev)
       
    def moveToNext(self):
        print('mmmmmmmmmmmmoooved')
        self.ui.stackedWidget.slideInIdx(self.ui.stackedWidget.indexOf(self.ui.pagePassWord))
    
    def moveToPrev(self):
        self.ui.stackedWidget.slideInIdx(self.ui.stackedWidget.indexOf(self.ui.pageMainMenu))