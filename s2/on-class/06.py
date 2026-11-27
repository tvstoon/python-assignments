from PySide6.QtWidgets import QVBoxLayout, QApplication, QHBoxLayout, QLabel, QLineEdit, QPushButton, QWidget


app = QApplication()
v_box = QVBoxLayout()

label_name = QLabel("name")

label_age = QLabel("age")


h_box_name = QHBoxLayout()
h_box_age = QHBoxLayout()
lineedit_name = QLineEdit()

lineedit_age = QLineEdit()

pushbutton = QPushButton("create")


def abc():
    aaa = lineedit_name.text()
    bbb = lineedit_age.text()
    ccc = {"name": aaa, "age": bbb}
    print(aaa)
    print(bbb)
    print(ccc)


pushbutton.clicked.connect(abc)


wgt = QWidget()

h_box_name.addWidget(label_name)
h_box_name.addWidget(lineedit_name)


h_box_age.addWidget(label_age)
h_box_age.addWidget(lineedit_age)

v_box.addLayout(h_box_name)
v_box.addLayout(h_box_age)
v_box.addWidget(pushbutton)

wgt.setLayout(v_box)

wgt.show()

app.exec()
