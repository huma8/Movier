# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'player.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QMenu, QMenuBar, QSizePolicy,
    QSlider, QSpacerItem, QStatusBar, QToolButton,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 720)
        self.actionOpen = QAction(MainWindow)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionSave = QAction(MainWindow)
        self.actionSave.setObjectName(u"actionSave")
        self.actionSave_As = QAction(MainWindow)
        self.actionSave_As.setObjectName(u"actionSave_As")
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.VideoPlayerFrame = QFrame(self.centralwidget)
        self.VideoPlayerFrame.setObjectName(u"VideoPlayerFrame")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.VideoPlayerFrame.sizePolicy().hasHeightForWidth())
        self.VideoPlayerFrame.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.VideoPlayerFrame)

        self.VideoSlider = QSlider(self.centralwidget)
        self.VideoSlider.setObjectName(u"VideoSlider")
        self.VideoSlider.setOrientation(Qt.Horizontal)

        self.verticalLayout_2.addWidget(self.VideoSlider)

        self.ControlFrame = QFrame(self.centralwidget)
        self.ControlFrame.setObjectName(u"ControlFrame")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.ControlFrame.sizePolicy().hasHeightForWidth())
        self.ControlFrame.setSizePolicy(sizePolicy1)
        self.ControlFrame.setMinimumSize(QSize(0, 0))
        self.ControlFrame.setFrameShape(QFrame.NoFrame)
        self.ControlFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.ControlFrame)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_5)

        self.ProgramLabel = QLabel(self.ControlFrame)
        self.ProgramLabel.setObjectName(u"ProgramLabel")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.ProgramLabel.sizePolicy().hasHeightForWidth())
        self.ProgramLabel.setSizePolicy(sizePolicy2)
        font = QFont()
        font.setFamilies([u"MV Boli"])
        font.setPointSize(14)
        font.setItalic(False)
        self.ProgramLabel.setFont(font)
        self.ProgramLabel.setAutoFillBackground(False)
        self.ProgramLabel.setFrameShape(QFrame.NoFrame)
        self.ProgramLabel.setFrameShadow(QFrame.Plain)
        self.ProgramLabel.setScaledContents(False)
        self.ProgramLabel.setAlignment(Qt.AlignCenter)
        self.ProgramLabel.setMargin(10)

        self.horizontalLayout_2.addWidget(self.ProgramLabel)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.SettingsFrame = QFrame(self.ControlFrame)
        self.SettingsFrame.setObjectName(u"SettingsFrame")
        sizePolicy2.setHeightForWidth(self.SettingsFrame.sizePolicy().hasHeightForWidth())
        self.SettingsFrame.setSizePolicy(sizePolicy2)
        self.SettingsFrame.setFrameShape(QFrame.StyledPanel)
        self.SettingsFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.SettingsFrame)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(10, 10, 10, 10)
        self.FullscreenButton = QToolButton(self.SettingsFrame)
        self.FullscreenButton.setObjectName(u"FullscreenButton")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.FullscreenButton.sizePolicy().hasHeightForWidth())
        self.FullscreenButton.setSizePolicy(sizePolicy3)
        self.FullscreenButton.setMinimumSize(QSize(50, 30))
        self.FullscreenButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.FullscreenButton)

        self.SettingsButton = QToolButton(self.SettingsFrame)
        self.SettingsButton.setObjectName(u"SettingsButton")
        self.SettingsButton.setMinimumSize(QSize(115, 30))
        self.SettingsButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.SettingsButton.setCheckable(True)

        self.horizontalLayout.addWidget(self.SettingsButton)


        self.horizontalLayout_2.addWidget(self.SettingsFrame)

        self.horizontalSpacer = QSpacerItem(10, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.MainFrame = QFrame(self.ControlFrame)
        self.MainFrame.setObjectName(u"MainFrame")
        sizePolicy2.setHeightForWidth(self.MainFrame.sizePolicy().hasHeightForWidth())
        self.MainFrame.setSizePolicy(sizePolicy2)
        self.MainFrame.setFrameShape(QFrame.StyledPanel)
        self.MainFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.MainFrame)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(10, 10, 10, 10)
        self.RestartButton = QToolButton(self.MainFrame)
        self.RestartButton.setObjectName(u"RestartButton")
        self.RestartButton.setMinimumSize(QSize(50, 30))
        self.RestartButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_3.addWidget(self.RestartButton)

        self.StartButton = QToolButton(self.MainFrame)
        self.StartButton.setObjectName(u"StartButton")
        self.StartButton.setMinimumSize(QSize(50, 30))
        self.StartButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_3.addWidget(self.StartButton)

        self.PauseButton = QToolButton(self.MainFrame)
        self.PauseButton.setObjectName(u"PauseButton")
        sizePolicy3.setHeightForWidth(self.PauseButton.sizePolicy().hasHeightForWidth())
        self.PauseButton.setSizePolicy(sizePolicy3)
        self.PauseButton.setMinimumSize(QSize(50, 30))
        self.PauseButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_3.addWidget(self.PauseButton)

        self.FrameButton = QToolButton(self.MainFrame)
        self.FrameButton.setObjectName(u"FrameButton")
        sizePolicy3.setHeightForWidth(self.FrameButton.sizePolicy().hasHeightForWidth())
        self.FrameButton.setSizePolicy(sizePolicy3)
        self.FrameButton.setMinimumSize(QSize(50, 30))
        self.FrameButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_3.addWidget(self.FrameButton)


        self.horizontalLayout_2.addWidget(self.MainFrame)

        self.horizontalSpacer_2 = QSpacerItem(10, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)

        self.ListFrame = QFrame(self.ControlFrame)
        self.ListFrame.setObjectName(u"ListFrame")
        sizePolicy2.setHeightForWidth(self.ListFrame.sizePolicy().hasHeightForWidth())
        self.ListFrame.setSizePolicy(sizePolicy2)
        self.ListFrame.setFrameShape(QFrame.StyledPanel)
        self.ListFrame.setFrameShadow(QFrame.Raised)
        self.ListFrame.setLineWidth(1)
        self.ListFrame.setMidLineWidth(0)
        self.horizontalLayout_4 = QHBoxLayout(self.ListFrame)
        self.horizontalLayout_4.setSpacing(10)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(10, 10, 10, 10)
        self.RepeatButton = QToolButton(self.ListFrame)
        self.RepeatButton.setObjectName(u"RepeatButton")
        self.RepeatButton.setMinimumSize(QSize(50, 30))
        self.RepeatButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.RepeatButton.setCheckable(True)
        self.RepeatButton.setAutoRepeat(True)

        self.horizontalLayout_4.addWidget(self.RepeatButton)

        self.ListButton = QToolButton(self.ListFrame)
        self.ListButton.setObjectName(u"ListButton")
        self.ListButton.setMinimumSize(QSize(50, 30))
        self.ListButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.ListButton.setCheckable(True)

        self.horizontalLayout_4.addWidget(self.ListButton)

        self.RandomButton = QToolButton(self.ListFrame)
        self.RandomButton.setObjectName(u"RandomButton")
        self.RandomButton.setMinimumSize(QSize(50, 30))
        self.RandomButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.RandomButton)

        self.PreviousButton = QToolButton(self.ListFrame)
        self.PreviousButton.setObjectName(u"PreviousButton")
        self.PreviousButton.setMinimumSize(QSize(50, 30))
        self.PreviousButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.PreviousButton)

        self.NextButton = QToolButton(self.ListFrame)
        self.NextButton.setObjectName(u"NextButton")
        self.NextButton.setMinimumSize(QSize(50, 30))
        self.NextButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.NextButton)


        self.horizontalLayout_2.addWidget(self.ListFrame)

        self.VolumeSlider = QSlider(self.ControlFrame)
        self.VolumeSlider.setObjectName(u"VolumeSlider")
        sizePolicy3.setHeightForWidth(self.VolumeSlider.sizePolicy().hasHeightForWidth())
        self.VolumeSlider.setSizePolicy(sizePolicy3)
        self.VolumeSlider.setOrientation(Qt.Horizontal)

        self.horizontalLayout_2.addWidget(self.VolumeSlider)


        self.verticalLayout_2.addWidget(self.ControlFrame)

        self.RewindButton = QToolButton(self.centralwidget)
        self.RewindButton.setObjectName(u"RewindButton")
        self.RewindButton.setMinimumSize(QSize(50, 30))
        self.RewindButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_2.addWidget(self.RewindButton)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1280, 22))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionOpen)
        self.menuFile.addAction(self.actionSave)
        self.menuFile.addAction(self.actionSave_As)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"Open", None))
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.actionSave_As.setText(QCoreApplication.translate("MainWindow", u"Save As", None))
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.ProgramLabel.setText(QCoreApplication.translate("MainWindow", u"MOVIER", None))
#if QT_CONFIG(tooltip)
        self.FullscreenButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.FullscreenButton.setText(QCoreApplication.translate("MainWindow", u"Fullscreen", None))
#if QT_CONFIG(tooltip)
        self.SettingsButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.SettingsButton.setText(QCoreApplication.translate("MainWindow", u"Advanced Settings", None))
#if QT_CONFIG(tooltip)
        self.RestartButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.RestartButton.setAccessibleDescription("")
#endif // QT_CONFIG(accessibility)
        self.RestartButton.setText(QCoreApplication.translate("MainWindow", u"Restart", None))
#if QT_CONFIG(tooltip)
        self.StartButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.StartButton.setText(QCoreApplication.translate("MainWindow", u"Start", None))
#if QT_CONFIG(tooltip)
        self.PauseButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.PauseButton.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
#if QT_CONFIG(tooltip)
        self.FrameButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.FrameButton.setText(QCoreApplication.translate("MainWindow", u"Frameby", None))
#if QT_CONFIG(tooltip)
        self.RepeatButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.RepeatButton.setText(QCoreApplication.translate("MainWindow", u"Repeat", None))
#if QT_CONFIG(tooltip)
        self.ListButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.ListButton.setText(QCoreApplication.translate("MainWindow", u"List", None))
#if QT_CONFIG(tooltip)
        self.RandomButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.RandomButton.setText(QCoreApplication.translate("MainWindow", u"Random", None))
#if QT_CONFIG(tooltip)
        self.PreviousButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.PreviousButton.setText(QCoreApplication.translate("MainWindow", u"Previous", None))
#if QT_CONFIG(tooltip)
        self.NextButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.NextButton.setText(QCoreApplication.translate("MainWindow", u"Next", None))
#if QT_CONFIG(tooltip)
        self.RewindButton.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.RewindButton.setText(QCoreApplication.translate("MainWindow", u"Rewind", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

