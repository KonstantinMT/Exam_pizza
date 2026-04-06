from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt6.QtCore import QTimer, Qt
import sys

#----------------------------------------------------------------
#             КЛАССЫ ПИЦЦ
#-----------------------------------------------------------------
class Pizza:
    def __init__(self, name, dough, sauce, toppings, price):
        self.name = name
        self.dough = dough
        self.sauce = sauce
        self.toppings = toppings
        self.price = price

    def pizza_preparation(self):
        return (f"Пицца: {self.name},\n"
                f"тесто: {self.dough},\n"
                f"соус: {self.sauce},\n"
                f"ингредиенты: {', '.join(self.toppings)}")

    def baking(self):
        return f"Пицца {self.name} печётся"

    def cutting(self):
        return f"Пицца нарезается"

    def packaging(self):
        return f"Пицца упаковывается"

class PizzaPepperoni(Pizza):
    def __init__(self):
        super().__init__(
            "Пепперони",
            "тонкое дрожжевое тесто",
            "томатный",
            ["пепперони", "салями", "сыр"],
            12
        )

class PizzaBBQ(Pizza):
    def __init__(self):
        super().__init__(
            "Барбекю",
            "классическое дрожжевое тесто",
            "барбекю",
            ["ветчина", "бекон", "шампиньоны", "сыр"],
            13
        )

class PizzaSeafood(Pizza):
    def __init__(self):
        super().__init__(
            "Дары моря",
            "пышное дрожжевое тесто",
            "том ям",
            ["креветки", "кальмары", "мидии", "моцарелла"],
            15
        )

#----------------------------------------------------------------
#             КЛАСС ЗАКАЗА
#-----------------------------------------------------------------
class Order:
    def __init__(self):
        self.pizzas = []

    def add_pizza(self, pizza):
        self.pizzas.append(pizza)

    def total_prices(self):
        return sum(x.price for x in self.pizzas)

    def show_order(self):
        if not self.pizzas:
            return "Заказ пуст"
        text = "Ваш заказ:\n"
        for i, pizza in enumerate(self.pizzas, start=1):
            text += f"{i}. {pizza.name} ({pizza.price}$)\n"
        text += f"\nИтого: {self.total_prices()}$"
        return text

# --------------------------------------------------------------------
#                      ЗДЕСЬ РАБОТА С GUI
# ----------------------------------------------------------------------
def application():
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("Пиццерия")
    window.setGeometry(250, 250, 500, 600)

    welcome_label = QLabel("Добро пожаловать в нашу пиццерию", window)
    welcome_label.setGeometry(50, 50, 400, 50)
    welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    welcome_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #FFCC00;")

    btn = QPushButton("Заказать", window)
    btn.setGeometry(150, 250, 200, 100)

    menu = QtWidgets.QTextEdit(window)
    menu.setReadOnly(True)
    menu.setGeometry(50, 50, 175, 250)
    menu.hide()
    menu.setStyleSheet("""
        QTextEdit {
            background-color: #fff8dc;
            border: 2px solid #8b4513;
            border-radius: 10px;
            font-size: 15px;
            font-weight: bold;
            color: #003399;
            padding: 10px;
        }
    """)

    btn_pizza_pepperoni = QPushButton("Пепперони", window)
    btn_pizza_pepperoni.setGeometry(275, 50, 175, 70)
    btn_pizza_pepperoni.hide()

    btn_pizza_bbq = QPushButton("Барбекю", window)
    btn_pizza_bbq.setGeometry(275, 140, 175, 70)
    btn_pizza_bbq.hide()

    btn_pizza_seafood = QPushButton("Дары моря", window)
    btn_pizza_seafood.setGeometry(275, 230, 175, 70)
    btn_pizza_seafood.hide()

    btn_pizza_pepperoni.setObjectName("pizzaButton")
    btn_pizza_bbq.setObjectName("pizzaButton")
    btn_pizza_seafood.setObjectName("pizzaButton")

    window.setStyleSheet("""
        QPushButton#pizzaButton {
            background-color: #ffcc66;
            border: 2px solid #cc8800;
            border-radius: 8px;
            font-size: 18px;
            padding: 5px;
            color: black;
        }
        QPushButton#pizzaButton:hover {
            background-color: #CC9900;
        }

        QPushButton#confirmButton {
            background-color: #00CC33;
            border: 2px solid #009900;
            border-radius: 8px;
            font-size: 18px;
        }
        QPushButton#confirmButton:hover {
            background-color: #009900;
        }

        QPushButton#cancelButton {
            background-color: #FF0000;
            border: 2px solid #CC0033;
            border-radius: 8px;
            font-size: 18px;
        }
        QPushButton#cancelButton:hover {
            background-color: #CC0033;
        }

        QPushButton#doneButton {
            background-color: #0000CC;
            border: 2px solid #003399;
            border-radius: 8px;
            font-size: 18px;
        }
        QPushButton#doneButton:hover {
            background-color: #003399;
        }

        QPushButton#choiceButton {
            background-color: #FF6666;
            border: 1px solid #CC0000;
            border-radius: 20px;
            font-size: 14px;
            color: white;
        }
        QPushButton#choiceButton:hover {
            background-color: #CC0000;
        }
    """)

    def lock_ui():
        btn_pizza_pepperoni.setEnabled(False)
        btn_pizza_bbq.setEnabled(False)
        btn_pizza_seafood.setEnabled(False)
        btn_confirm.setEnabled(False)

    def unlock_ui():
        btn_pizza_pepperoni.setEnabled(True)
        btn_pizza_bbq.setEnabled(True)
        btn_pizza_seafood.setEnabled(True)
        btn_confirm.setEnabled(True)

    order = Order()

    #--------------------- КНОПКИ ПОДТВЕРЖДЕНИЯ И ОТМЕНЫ ---------------------
    btn_confirm = QPushButton("Подтвердить", window)
    btn_confirm.setGeometry(275, 320, 175, 60)
    btn_confirm.hide()
    btn_confirm.setObjectName("confirmButton")

    btn_cancel = QPushButton("Отмена", window)
    btn_cancel.setGeometry(275, 390, 175, 60)
    btn_cancel.hide()
    btn_cancel.setObjectName("cancelButton")

    btn_done = QPushButton("Готово", window)
    btn_done.setGeometry(50, 320, 175, 60)
    btn_done.hide()
    btn_done.setObjectName("doneButton")

    #--------------------- КНОПКИ ВЫБОРА ---------------------
    def add_pepperoni():
        btn_done.hide()
        order.add_pizza(PizzaPepperoni())
        menu.setText(order.show_order())

    def add_bbq():
        btn_done.hide()
        lock_ui()
        menu.setText("Какое тесто выбрать?")

        btn_thin = QPushButton("Тонкое тесто", window)
        btn_thick = QPushButton("Толстое тесто", window)
        btn_thin.setGeometry(50, 320, 175, 60)
        btn_thick.setGeometry(50, 390, 175, 60)
        btn_thin.setObjectName("choiceButton")
        btn_thick.setObjectName("choiceButton")
        btn_thin.is_choice_btn = True
        btn_thick.is_choice_btn = True
        btn_thin.show()
        btn_thick.show()

        def choose_thin():
            pizza = PizzaBBQ()
            pizza.dough = "тонкое тесто"
            order.add_pizza(pizza)
            btn_thin.deleteLater()
            btn_thick.deleteLater()
            unlock_ui()
            menu.setText("Вы выбрали тонкое тесто\n\n" + order.show_order())

        def choose_thick():
            pizza = PizzaBBQ()
            pizza.dough = "толстое тесто"
            order.add_pizza(pizza)
            btn_thin.deleteLater()
            btn_thick.deleteLater()
            unlock_ui()
            menu.setText("Вы выбрали толстое тесто\n\n" + order.show_order())

        btn_thin.clicked.connect(choose_thin)
        btn_thick.clicked.connect(choose_thick)

    def add_seafood():
        btn_done.hide()
        lock_ui()
        menu.setText("Добавить морскую капусту?")

        btn_yes = QPushButton("Да", window)
        btn_no = QPushButton("Нет", window)
        btn_yes.setGeometry(50, 320, 175, 60)
        btn_no.setGeometry(50, 390, 175, 60)
        btn_yes.setObjectName("choiceButton")
        btn_no.setObjectName("choiceButton")
        btn_yes.is_choice_btn = True
        btn_no.is_choice_btn = True
        btn_yes.show()
        btn_no.show()

        def choose_yes():
            pizza = PizzaSeafood()
            pizza.toppings.append("морская капуста")
            order.add_pizza(pizza)
            btn_yes.deleteLater()
            btn_no.deleteLater()
            unlock_ui()
            menu.setText("Добавлена морская капуста\n\n" + order.show_order())

        def choose_no():
            pizza = PizzaSeafood()
            order.add_pizza(pizza)
            btn_yes.deleteLater()
            btn_no.deleteLater()
            unlock_ui()
            menu.setText("Без морской капусты\n\n" + order.show_order())

        btn_yes.clicked.connect(choose_yes)
        btn_no.clicked.connect(choose_no)

    btn_pizza_pepperoni.clicked.connect(add_pepperoni)
    btn_pizza_bbq.clicked.connect(add_bbq)
    btn_pizza_seafood.clicked.connect(add_seafood)

    #--------------------- ПОДТВЕРЖДЕНИЕ И ОТМЕНА ---------------------
    def reset_window():
        order.pizzas.clear()
        menu.clear()
        menu.hide()
        btn_pizza_pepperoni.hide()
        btn_pizza_bbq.hide()
        btn_pizza_seafood.hide()
        btn_confirm.hide()
        btn_cancel.hide()
        btn_done.hide()
        btn.show()
        welcome_label.show()

    def confirm_order():
        btn_done.hide()
        btn_confirm.hide()
        btn_cancel.hide()
        welcome_label.hide()
        if not order.pizzas:
            menu.setText("Заказ пуст!")
            return
        steps = []
        for pizza in order.pizzas:
            steps.append(pizza.pizza_preparation())
            steps.append(pizza.baking())
            steps.append(pizza.cutting())
            steps.append(pizza.packaging())
        steps.append("Заказ готов!")

        current_step = 0
        def show_next_step():
            nonlocal current_step
            if current_step < len(steps):
                menu.setText(steps[current_step])
                current_step += 1
                QTimer.singleShot(2000, show_next_step)
            else:
                menu.setText("Заказ готов!")
                btn_done.show()
        show_next_step()

    def cancel_order():
        order.pizzas.clear()
        menu.setText("Заказ отменён")
        unlock_ui()
        btn_done.show()

    btn_confirm.clicked.connect(confirm_order)
    btn_cancel.clicked.connect(cancel_order)

    #--------------------- ПОКАЗ МЕНЮ ---------------------
    def show_menu():
        btn_done.hide()
        btn.hide()
        welcome_label.hide()
        menu.setText("МЕНЮ\n\nПепперони - 12$\nБарбекю - 13$\nДары моря - 15$")
        menu.show()
        btn_pizza_pepperoni.show()
        btn_pizza_bbq.show()
        btn_pizza_seafood.show()
        btn_confirm.show()
        btn_cancel.show()

    btn.clicked.connect(show_menu)

    #--------------------- КНОПКА ГОТОВО ---------------------
    def finish_order():
        btn_done.hide()
        reset_window()

    btn_done.clicked.connect(finish_order)

    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    application()