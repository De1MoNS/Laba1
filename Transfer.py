from PyQt6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget, QLineEdit
import sys


# 1 Задание
class Transfer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Перекидыватель слов')
        self.setGeometry(300, 300, 300, 300)

        # Поля
        self.line_1 = QLineEdit(self)
        self.line_2 = QLineEdit(self)
        self.line_1.setGeometry(10, 120, 100, 30)
        self.line_2.setGeometry(190, 120, 100, 30)
        self.tran = True

        # Кнопка
        self.button = QPushButton('->', self)
        self.button.clicked.connect(self.click)
        self.button.setGeometry(135, 120, 30, 30)

    def click(self):
        if self.tran:
            text = self.line_1.text()
            self.line_2.setText(text)
            self.line_1.clear()
            self.button.setText("<-")
            self.tran = False
        else:
            text = self.line_2.text()
            self.line_1.setText(text)
            self.line_2.clear()
            self.button.setText("->")
            self.tran = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Transfer()
    window.show()
    sys.exit(app.exec())
