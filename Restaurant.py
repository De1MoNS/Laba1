import sys
from PyQt6.QtWidgets import QApplication, QWidget, QCheckBox, QSpinBox, QPlainTextEdit, QPushButton, QLabel


class RestaurantApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ресторан")
        self.setGeometry(100, 100, 700, 500)

        self.menu = {
            "Пицца": 450,
            "Паста": 380,
            "Салат": 320,
            "Стейк": 890,
            "Десерт": 280
        }

        self.init_ui()

    def init_ui(self):
        # Заголовок меню
        menu_label = QLabel("Выберите блюда:", self)
        menu_label.setGeometry(20, 20, 200, 30)

        # Создаем чекбоксы и спинбоксы
        y_pos = 60
        self.dish_widgets = {}

        for i, (dish, price) in enumerate(self.menu.items()):
            # Чекбокс
            cb = QCheckBox(f"{dish} - {price} руб.", self)
            cb.setGeometry(20, y_pos + i * 40, 200, 30)
            cb.toggled.connect(lambda checked, d=dish: self.toggle_dish(d, checked))

            # Спинбокс
            sb = QSpinBox(self)
            sb.setGeometry(250, y_pos + i * 40, 60, 30)
            sb.setRange(1, 10)
            sb.setValue(1)
            sb.valueChanged.connect(lambda value, d=dish: self.update_order(d, value))
            sb.setEnabled(False)

            self.dish_widgets[dish] = {'cb': cb, 'sb': sb, 'price': price}

        # Чек
        receipt_label = QLabel("Ваш заказ:", self)
        receipt_label.setGeometry(350, 20, 200, 30)

        self.receipt = QPlainTextEdit(self)
        self.receipt.setGeometry(350, 50, 300, 350)
        self.receipt.setReadOnly(True)

        # Кнопки
        update_btn = QPushButton("Обновить чек", self)
        update_btn.setGeometry(350, 410, 120, 30)
        update_btn.clicked.connect(self.update_receipt)

        clear_btn = QPushButton("Очистить", self)
        clear_btn.setGeometry(480, 410, 120, 30)
        clear_btn.clicked.connect(self.clear_all)

    def toggle_dish(self, dish, checked):
        self.dish_widgets[dish]['sb'].setEnabled(checked)
        self.update_receipt()

    def update_order(self, dish, quantity):
        self.update_receipt()

    def update_receipt(self):
        text = "Ваш заказ\n\n"
        total = 0

        for dish, widgets in self.dish_widgets.items():
            if widgets['cb'].isChecked():
                qty = widgets['sb'].value()
                cost = widgets['price'] * qty
                text += f"{dish}: {qty} x {widgets['price']} = {cost} руб.\n"
                total += cost

        if total > 0:
            text += f"\nИтого: {total} руб."
        else:
            text = "Выберите блюда из меню"

        self.receipt.setPlainText(text)

    def clear_all(self):
        for widgets in self.dish_widgets.values():
            widgets['cb'].setChecked(False)
            widgets['sb'].setValue(1)
            widgets['sb'].setEnabled(False)
        self.receipt.setPlainText("Заказ очищен")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RestaurantApp()
    window.show()
    sys.exit(app.exec())
