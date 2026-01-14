import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QGroupBox, QFormLayout
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt

class RadarLogin(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("VATSIM Radar Client")
        self.setFixedSize(420, 360)

        # Global font
        self.setFont(QFont("B612", 10))

        # Background
        self.setStyleSheet("background-color: #000000;")

        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # ---- LOGIN BOX ----
        login_box = QGroupBox("Login")
        login_box.setStyleSheet("""
            QGroupBox {
                border: 3px solid #555;
                margin-top: 10px;
                background-color: #000000;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)

        login_layout = QFormLayout()
        login_layout.setSpacing(8)

        self.display_name = QLineEdit()
        self.cid = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)

        login_layout.addRow("Display Name", self.display_name)
        login_layout.addRow("CID", self.cid)
        login_layout.addRow("Password", self.password)

        login_box.setLayout(login_layout)

        # ---- POSITION BOX ----
        position_box = QGroupBox("Position")
        position_box.setStyleSheet(login_box.styleSheet())

        position_layout = QFormLayout()
        position_layout.setSpacing(8)

        self.sector = QLineEdit()
        self.rating = QLineEdit()
        self.info = QLineEdit()

        position_layout.addRow("Controlled Sector", self.sector)
        position_layout.addRow("Rating", self.rating)
        position_layout.addRow("Info Line", self.info)

        position_box.setLayout(position_layout)

        # ---- CONNECT BUTTON ----
        connect_btn = QPushButton("Connect")
        connect_btn.setFixedWidth(150)
        connect_btn.setStyleSheet("""
            QPushButton {
                border: 2px solid #333;
                background-color: #d0d0d0;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #bcbcbc;
            }
        """)

        # ---- ASSEMBLE ----
        main_layout.addWidget(login_box)
        main_layout.addWidget(position_box)
        main_layout.addStretch()
        main_layout.addWidget(connect_btn, alignment=Qt.AlignCenter)


app = QApplication(sys.argv)
window = RadarLogin()
window.show()
sys.exit(app.exec())
