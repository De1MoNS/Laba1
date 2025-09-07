from PyQt6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget, QLineEdit
import sys


# 2 Задание
class Calculation(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Вычисление")
        self.setGeometry(300, 300, 800, 300)
        # Поля
        self.line_1 = QLineEdit(self)
        self.line_2 = QLineEdit(self)
        self.line_1.setGeometry(20, 75, 200, 30)
        self.line_2.setGeometry(580, 75, 200, 30)

        # Кнопка
        self.button = QPushButton("Вычислить", self)
        self.button.setGeometry(300, 75, 200, 30)
        self.button.clicked.connect(self.calcul)

    def calcul(self):
        try:
            result = eval(self.line_1.text())
            self.line_2.setText(str(result))
        except:
            self.line_2.setText("Введите данные")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculation()
    window.show()
    sys.exit(app.exec())
