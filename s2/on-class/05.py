from PySide6.QtWidgets import QApplication,  QPushButton, QVBoxLayout, QWidget

app = QApplication()

win = QWidget()

push_button_2 = QPushButton("Start")


def clickbutton():
    print("kdjh")


push_button_2.clicked.connect(clickbutton)


V_layout_1 = QVBoxLayout()

V_layout_1.addWidget(push_button_2)

win.setLayout(V_layout_1)
win.show()
app.exec()
