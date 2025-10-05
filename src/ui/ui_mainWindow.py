# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QWidget)

from ui.cutomLineEdite import CustomLineEdite
from ui.slidingStackedWidget import SlidingStackedWidget
# import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_3 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.stackedWidget = SlidingStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.pageID = QWidget()
        self.pageID.setObjectName(u"pageID")
        self.horizontalLayout = QHBoxLayout(self.pageID)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer_IDL = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_IDL)

        self.lineEditID = CustomLineEdite(self.pageID)
        self.lineEditID.setObjectName(u"lineEditID")
        self.lineEditID.setMinimumSize(QSize(200, 50))
        font = QFont()
        font.setPointSize(16)
        self.lineEditID.setFont(font)
        self.lineEditID.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.lineEditID)

        self.horizontalSpacer_IDR = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_IDR)

        self.stackedWidget.addWidget(self.pageID)
        self.pagePassWord = QWidget()
        self.pagePassWord.setObjectName(u"pagePassWord")
        self.horizontalLayout_2 = QHBoxLayout(self.pagePassWord)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_PassWordL = QSpacerItem(248, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_PassWordL)

        self.lineEditPassWord = CustomLineEdite(self.pagePassWord)
        self.lineEditPassWord.setObjectName(u"lineEditPassWord")
        self.lineEditPassWord.setMinimumSize(QSize(200, 50))
        self.lineEditPassWord.setFont(font)
        self.lineEditPassWord.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lineEditPassWord)

        self.horizontalSpacer_PassWordR = QSpacerItem(248, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_PassWordR)

        self.stackedWidget.addWidget(self.pagePassWord)
        self.pageMainMenu = QWidget()
        self.pageMainMenu.setObjectName(u"pageMainMenu")
        self.horizontalLayout_4 = QHBoxLayout(self.pageMainMenu)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton = QPushButton(self.pageMainMenu)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout_4.addWidget(self.pushButton)

        self.stackedWidget.addWidget(self.pageMainMenu)

        self.horizontalLayout_3.addWidget(self.stackedWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 23))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lineEditID.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0627\u0644\u0645\u0639\u0631\u0641...", None))
        self.lineEditPassWord.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0643\u0644\u0645\u0629 \u0627\u0644\u0639\u0628\u0648\u0631...", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
    # retranslateUi

