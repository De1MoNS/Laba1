import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout


class MorseCodeApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Азбука Морзе')
        self.setGeometry(300, 300, 600, 250)

        # Поле
        self.input_field = QLineEdit()

        # Словарь
        self.morse_code = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
            'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
            'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
            'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
            'Z': '--..'
        }

        # Кнопки в цикле
        letters_layout = QHBoxLayout()

        for letter in sorted(self.morse_code.keys()):
            button = QPushButton(letter)
            button.clicked.connect(lambda checked, l=letter: self.add_morse_code(l))
            button.setFixedSize(35, 35)
            letters_layout.addWidget(button)

        # Основной layout
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.input_field)
        main_layout.addLayout(letters_layout)

        self.setLayout(main_layout)

    def add_morse_code(self, letter):
        current_text = self.input_field.text()
        morse = self.morse_code[letter]
        self.input_field.setText(current_text + morse + ' ')

    def clear_field(self):
        self.input_field.clear()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MorseCodeApp()
    window.show()
    sys.exit(app.exec())
