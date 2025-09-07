from PyQt6.QtWidgets import QApplication, QLineEdit, QPushButton, QVBoxLayout, QWidget, QLabel, QCheckBox
import sys


# 3 Задание
class CheckBox(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Чекбоксы")
        self.setGeometry(300, 300, 400, 300)

        self.line_1 = QLineEdit("Поле", self)
        self.label_1 = QLabel("Первая Метка", self)
        self.label_2 = QLabel("Вторая метка", self)

        self.line_1.setGeometry(200, 30, 150, 30)
        self.label_1.setGeometry(200, 70, 150, 30)
        self.label_2.setGeometry(200, 110, 150, 30)

        self.checkbox_1 = QCheckBox("Скрыть поле", self)
        self.checkbox_2 = QCheckBox("Скрыть первую метку", self)
        self.checkbox_3 = QCheckBox("Скрыть вторую метку", self)

        self.checkbox_1.setGeometry(30, 30, 150, 30)
        self.checkbox_2.setGeometry(30, 70, 150, 30)
        self.checkbox_3.setGeometry(30, 110, 150, 30)

        self.checkbox_1.setChecked(True)
        self.checkbox_2.setChecked(True)
        self.checkbox_3.setChecked(True)

        self.checkbox_1.stateChanged.connect(self.check)
        self.checkbox_2.stateChanged.connect(self.check)
        self.checkbox_3.stateChanged.connect(self.check)

    def check(self):
        b = self.sender()

        if b == self.checkbox_1:
            self.line_1.setVisible(b.isChecked())
        elif b == self.checkbox_2:
            self.label_1.setVisible(b.isChecked())
        elif b == self.checkbox_3:
            self.label_2.setVisible(b.isChecked())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CheckBox()
    window.show()
    sys.exit(app.exec())
