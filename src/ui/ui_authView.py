# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'authView.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QSizePolicy, QSpacerItem, QWidget)

class Ui_AuthView(QWidget):
    def setupUi(self, AuthView):
        if not AuthView.objectName():
            AuthView.setObjectName(u"AuthView")
        AuthView.resize(400, 300)
        AuthView.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.gridLayout = QGridLayout(AuthView)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, -1, 0, -1)
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.label = QLabel(AuthView)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.lineEdit = QLineEdit(AuthView)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(100, 40))
        self.lineEdit.setMaximumSize(QSize(200, 40))
        font = QFont()
        font.setPointSize(16)
        self.lineEdit.setFont(font)

        self.horizontalLayout.addWidget(self.lineEdit)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.gridLayout.addLayout(self.horizontalLayout, 0, 0, 1, 1)


        self.retranslateUi(AuthView)

        QMetaObject.connectSlotsByName(AuthView)
    # setupUi

    def retranslateUi(self, AuthView):
        AuthView.setWindowTitle(QCoreApplication.translate("AuthView", u"Form", None))
        self.label.setText(QCoreApplication.translate("AuthView", u"\u0627\u0644\u0645\u0639\u0631\u0641 :", None))
    # retranslateUi

