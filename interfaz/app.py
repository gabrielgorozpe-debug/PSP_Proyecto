from PyQt5.QtWidgets import *
from ui_main import Ui_MainWindow
from logica.calculadora import CalculadoraPSP


class App(QMainWindow, CalculadoraPSP):

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.calcular)

        
        self.setStyleSheet("""
        QMainWindow { background-color: #f5f7fa; }
        QLabel { font-size: 14px; }
        QPushButton {
            background-color: #1abc9c;
            color: white;
            border-radius: 10px;
            padding: 8px;
        }
        QPushButton:hover { background-color: #16a085; }
        """)


    def calcular(self):
        x = []
        y = []

        for i in range(self.ui.tableWidget.rowCount()):
            item_x = self.ui.tableWidget.item(i, 0)
            item_y = self.ui.tableWidget.item(i, 1)

            if not item_x or not item_y:
                continue

            try:
                x.append(float(item_x.text()))
                y.append(float(item_y.text()))
            except:
                QMessageBox.warning(self, "Error", f"Fila {i+1} inválida")
                return

        if len(x) < 3:
            QMessageBox.warning(self, "Error", "Mínimo 3 datos")
            return

        b0, b1 = self.regresion(x, y)
        r, r2 = self.correlacion(x, y)

        if b0 is None or r is None:
            QMessageBox.warning(self, "Error", "Error en cálculo")
            return

        xk = 386
        yk = self.prediccion(b0, b1, xk)

        t, tail = self.significancia(r, len(x))
        upi, lpi = self.intervalo(x, y, b0, b1, xk)

       
        self.ui.label_b0.setText(f"{b0:.5f}")
        self.ui.label_b1.setText(f"{b1:.5f}")
        self.ui.label_r.setText(f"{r:.5f}")
        self.ui.label_r2.setText(f"{r2:.5f}")
        self.ui.label_pred.setText(f"{yk:.5f}")
        self.ui.label_tail.setText(f"{tail:.8f}")
        self.ui.label_upi.setText(f"{upi:.2f}")
        self.ui.label_lpi.setText(f"{lpi:.2f}")
        self.ui.label_t.setText(f"{t:.5f}")