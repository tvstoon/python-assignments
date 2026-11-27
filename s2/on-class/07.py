from PySide6.QtWidgets import QApplication, QVBoxLayout, QLabel, QLineEdit, QWidget, QPushButton, QHBoxLayout


app = QApplication()

hbox = QHBoxLayout()

vbox = QVBoxLayout()

button = QPushButton("create")

label = QLabel("nema")

lineedit = QLineEdit()

wgt = QWidget()


list_a = []


def aaa():
    bbb = lineedit.text()
    file = open("D:/Project/Classes/Private/Samyar/s2/on-class/08.txt", "a")
    file.write(bbb)


button.clicked.connect(aaa)

hbox.addWidget(label)
hbox.addWidget(lineedit)

vbox.addLayout(hbox)

vbox.addWidget(button)

wgt.setLayout(vbox)

wgt.show()

app.exec()
