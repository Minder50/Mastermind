import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QPushButton, QMessageBox
from PySide6.QtCore import Qt, QMimeData
from PySide6.QtGui import QDrag, QPixmap, QIcon
import random
from pathlib import Path


def ruta_recurso(nombre):
    return str(Path(__file__).resolve().parent / "Recursos" / nombre)


class Principal(QWidget):
    Intentos = 6

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Juego de Mastermind")
        self.setWindowIcon(QIcon(ruta_recurso("Mastermind.ico")))

        self.zocalosdeRespuesta = list()
        self.zocalos = list()

        self.b_comprobar = QPushButton("Comprobar")
        self.b_nuevo = QPushButton("Nuevo Juego")

        self.b_comprobar.clicked.connect(self.Comprobar)
        self.b_nuevo.clicked.connect(self.Nuevo)

        self.vertical = QVBoxLayout(self)
        self.vertical.addWidget(self.b_comprobar)
        self.vertical.addWidget(self.b_nuevo)

    def Comprobar(self):
        if (self.Intentos < 6) and (
            self.zocalos[len(self.zocalos)-1].label1.Combinacion > 0 and
            self.zocalos[len(self.zocalos)-1].label2.Combinacion > 0 and
            self.zocalos[len(self.zocalos)-1].label3.Combinacion > 0 and
            self.zocalos[len(self.zocalos)-1].label4.Combinacion > 0):

                self.Comprobacion_Zocalo()
                if (self.zocalos[len(self.zocalos)-1].label1.Combinacion == self.zocalos[0].label1.Combinacion and
                    self.zocalos[len(self.zocalos)-1].label2.Combinacion == self.zocalos[0].label2.Combinacion and
                    self.zocalos[len(self.zocalos)-1].label3.Combinacion == self.zocalos[0].label3.Combinacion and
                    self.zocalos[len(self.zocalos)-1].label4.Combinacion == self.zocalos[0].label4.Combinacion):
                        self.Intentos = 6
                        self.zocalos[1].label1.Desactivo = False
                        self.zocalos[1].label2.Desactivo = False
                        self.zocalos[1].label3.Desactivo = False
                        self.zocalos[1].label4.Desactivo = False
                        QMessageBox.information(self,"Ganaste!!!","Felicidades.")
                        self.zocalos[0].Resultado()
                else:
                    if self.Intentos + 1 < 6:
                        self.Sumar_Zocalo()
                        self.zocalos[len(self.zocalos)-2].label1.activo = False
                        self.zocalos[len(self.zocalos)-2].label2.activo = False
                        self.zocalos[len(self.zocalos)-2].label3.activo = False
                        self.zocalos[len(self.zocalos)-2].label4.activo = False
                        self.zocalos[len(self.zocalos)-2].label1.Desactivo = False
                        self.zocalos[len(self.zocalos)-2].label2.Desactivo = False
                        self.zocalos[len(self.zocalos)-2].label3.Desactivo = False
                        self.zocalos[len(self.zocalos)-2].label4.Desactivo = False
                self.Intentos += 1
                if self.Intentos == 6:
                    self.zocalos[1].label1.Desactivo = False
                    self.zocalos[1].label2.Desactivo = False
                    self.zocalos[1].label3.Desactivo = False
                    self.zocalos[1].label4.Desactivo = False
                    QMessageBox.information(self,"Perdiste!!!", "Limite de intentos.")

    def Nuevo(self):
        self.Intentos = 1
        self.Borrar_Zocalo()
        self.Sumar_Zocalo()
        self.Sumar_Zocalo()
        self.Sumar_Zocalo()
        self.adjustSize()

    def Sumar_Zocalo(self):
        self.zocalos.append(Zocalos(self))
        if (len(self.zocalos) == 1):
            self.zocalos[0].label1.Desactivo = False
            self.zocalos[0].label2.Desactivo = False
            self.zocalos[0].label3.Desactivo = False
            self.zocalos[0].label4.Desactivo = False
            self.zocalos[0].label1.activo = False
            self.zocalos[0].label2.activo = False
            self.zocalos[0].label3.activo = False
            self.zocalos[0].label4.activo = False
            self.zocalos[0].label1.Combinaciones()
            self.zocalos[0].label2.Combinaciones()
            self.zocalos[0].label3.Combinaciones()
            self.zocalos[0].label4.Combinaciones()
            self.zocalos[len(self.zocalos)-1].S_Cargar_Imagen(uno=ruta_recurso("Interrogacion.png"), dos=ruta_recurso("Interrogacion.png"),
                                tres=ruta_recurso("Interrogacion.png"), cuatro=ruta_recurso("Interrogacion.png"))
            self.vertical.insertWidget(0, self.zocalos[0])
            #self.zocalos[0].Resultado()
        elif (len(self.zocalos) == 2):
            self.zocalos[len(self.zocalos)-1].label1.activo = False
            self.zocalos[len(self.zocalos)-1].label2.activo = False
            self.zocalos[len(self.zocalos)-1].label3.activo = False
            self.zocalos[len(self.zocalos)-1].label4.activo = False

            self.zocalos[len(self.zocalos)-1].S_Cargar_Imagen(uno=ruta_recurso("Rojo.png"), dos=ruta_recurso("Azul.png"),
                                tres=ruta_recurso("Verde.png"), cuatro=ruta_recurso("Amarillo.png"))
            self.vertical.insertWidget(1, self.zocalos[len(self.zocalos)-1])
        elif (len(self.zocalos) > 2):
            self.zocalos[len(self.zocalos)-1].label1.Desactivo = False
            self.zocalos[len(self.zocalos)-1].label2.Desactivo = False
            self.zocalos[len(self.zocalos)-1].label3.Desactivo = False
            self.zocalos[len(self.zocalos)-1].label4.Desactivo = False
            self.zocalos[len(self.zocalos)-1].S_Cargar_Imagen()
            self.vertical.insertWidget(1, self.zocalos[len(self.zocalos)-1])

    def Borrar_Zocalo(self):
        for zocalo in self.zocalos:
            self.vertical.removeWidget(zocalo)
            zocalo.setParent(None)
            zocalo.deleteLater()
        self.zocalos = []
        self.zocalosdeRespuesta.clear()

    def Comprobacion_Zocalo(self):
        Indice = 1
        Posicion = {"rojo":0,"azul":0,"verde":0,"amarillo":0}
        lista_solucion = []
        lista_combinacion = []
        resultado = []
        contador = 1

        while contador < 5:
            if contador == 1:
                if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 1:
                    Posicion["rojo"] += 1
                if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 2:
                    Posicion["azul"] += 1
                if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 3:
                    Posicion["verde"] += 1
                if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 4:
                    Posicion["amarillo"] += 1
            if contador == 2:
                if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 1:
                    Posicion["rojo"] += 1
                if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 2:
                    Posicion["azul"] += 1
                if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 3:
                    Posicion["verde"] += 1
                if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 4:
                    Posicion["amarillo"] += 1
            if contador == 3:
                if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 1:
                    Posicion["rojo"] += 1
                if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 2:
                    Posicion["azul"] += 1
                if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 3:
                    Posicion["verde"] += 1
                if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 4:
                    Posicion["amarillo"] += 1
            if contador == 4:
                if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 1:
                    Posicion["rojo"] += 1
                if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 2:
                    Posicion["azul"] += 1
                if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 3:
                    Posicion["verde"] += 1
                if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 4:
                    Posicion["amarillo"] += 1
            contador += 1

        self.zocalosdeRespuesta.append(ZocalosdeRespuesta())

        resultado = [
            self.zocalos[0].label1.Combinacion,
            self.zocalos[0].label2.Combinacion,
            self.zocalos[0].label3.Combinacion,
            self.zocalos[0].label4.Combinacion]

        lista_solucion = [
            self.zocalos[0].label1.Combinacion,
            self.zocalos[0].label2.Combinacion,
            self.zocalos[0].label3.Combinacion,
            self.zocalos[0].label4.Combinacion]

        lista_combinacion = [
            self.zocalos[len(self.zocalos)-1].label1.Combinacion,
            self.zocalos[len(self.zocalos)-1].label2.Combinacion,
            self.zocalos[len(self.zocalos)-1].label3.Combinacion,
            self.zocalos[len(self.zocalos)-1].label4.Combinacion]

        if (self.zocalos[len(self.zocalos)-1].label1.Combinacion == self.zocalos[0].label1.Combinacion):
            self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1].Cargar_Imagen(Indice, ruta_recurso("Negro.png"))

            resultado[0] = 0

            if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 1:
                Posicion["rojo"] -= 1
            if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 2:
                Posicion["azul"] -= 1
            if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 3:
                Posicion["verde"] -= 1
            if self.zocalos[len(self.zocalos)-1].label1.Combinacion == 4:
                Posicion["amarillo"] -= 1
            Indice +=1
        if (self.zocalos[len(self.zocalos)-1].label2.Combinacion == self.zocalos[0].label2.Combinacion):
            self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1].Cargar_Imagen(Indice, ruta_recurso("Negro.png"))

            resultado[1] = 0

            if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 1:
                Posicion["rojo"] -= 1
            if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 2:
                Posicion["azul"] -= 1
            if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 3:
                Posicion["verde"] -= 1
            if self.zocalos[len(self.zocalos)-1].label2.Combinacion == 4:
                Posicion["amarillo"] -= 1
            Indice +=1
        if (self.zocalos[len(self.zocalos)-1].label3.Combinacion == self.zocalos[0].label3.Combinacion):
            self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1].Cargar_Imagen(Indice, ruta_recurso("Negro.png"))

            resultado[2] = 0

            if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 1:
                Posicion["rojo"] -= 1
            if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 2:
                Posicion["azul"] -= 1
            if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 3:
                Posicion["verde"] -= 1
            if self.zocalos[len(self.zocalos)-1].label3.Combinacion == 4:
                Posicion["amarillo"] -= 1
            Indice +=1
        if (self.zocalos[len(self.zocalos)-1].label4.Combinacion == self.zocalos[0].label4.Combinacion):
            self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1].Cargar_Imagen(Indice, ruta_recurso("Negro.png"))

            resultado[3] = 0

            if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 1:
                Posicion["rojo"] -= 1
            if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 2:
                Posicion["azul"] -= 1
            if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 3:
                Posicion["verde"] -= 1
            if self.zocalos[len(self.zocalos)-1].label4.Combinacion == 4:
                Posicion["amarillo"] -= 1
            Indice +=1

        for i in range(4):
            cuenta = lista_combinacion[i]
            if cuenta == 1:
                control = Posicion["rojo"]>0
            if cuenta == 2:
                control = Posicion["azul"]>0
            if cuenta == 3:
                control = Posicion["verde"]>0
            if cuenta == 4:
                control = Posicion["amarillo"]>0

            indice_resultado = next((i for i, x in enumerate(resultado) if (x == cuenta and control)), -1)

            if (not indice_resultado == -1 and not
                indice_resultado==lista_combinacion.index(cuenta) and
                resultado[indice_resultado] == cuenta):

                resultado[indice_resultado] = 0

                if cuenta == 1:
                    Posicion["rojo"] -= 1
                if cuenta == 2:
                    Posicion["azul"] -= 1
                if cuenta == 3:
                    Posicion["verde"] -= 1
                if cuenta == 4:
                    Posicion["amarillo"] -= 1

                self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1].Cargar_Imagen(Indice, ruta_recurso("Blanco.png"))
                Indice += 1

        self.zocalos[len(self.zocalos)-1].Inclusion(self.zocalosdeRespuesta[len(self.zocalosdeRespuesta)-1])

class ZocaloLabel(QLabel):
    def __init__(self, activo=True, activo1 = True):
        super().__init__()
        self.Posicion = 0
        self.Combinacion = 0
        self.activo = activo   # ← ahora es por instancia
        self.Desactivo = activo1   # ← ahora es por instancia
        self.setAcceptDrops(True)
        self.setFixedSize(64, 64)
        self.setScaledContents(True)
        #self.setStyleSheet("background: #ddd; border: 1px solid #444;")

    def Combinaciones(self):
        self.Combinacion = random.randint(1,4)

    def mouseMoveEvent(self, event):
        if not self.Desactivo:
            return  # ← este zócalo NO puede iniciar drag

        if event.buttons() & Qt.LeftButton and self.pixmap() is not None:
            drag = QDrag(self)
            mime = QMimeData()
            mime.setImageData(self.pixmap())
            mime.setText(str(self.Posicion))
            drag.setMimeData(mime)
            drag.exec(Qt.MoveAction)

    def dragEnterEvent(self, event):
        if not self.activo:
            return  # ← este zócalo NO acepta drops

        if event.mimeData().hasImage():            
            event.acceptProposedAction()

    def dropEvent(self, event):
        if not self.activo:
            return  # ← este zócalo NO recibe imágenes

        pixmap = event.mimeData().imageData()
        self.setPixmap(pixmap)
        numero = int(event.mimeData().text())
        self.Combinacion = numero

        event.acceptProposedAction()

class Zocalos(QWidget):
    colores = ["Rojo.png","Azul.png","Verde.png","Amarillo.png"]

    def Inclusion(self, widget):
        self.layout.addWidget(widget)

    def Resultado(self):
        self.Cargar_Imagen(1, ruta_recurso(self.colores[(self.label1.Combinacion)-1]))
        self.Cargar_Imagen(2, ruta_recurso(self.colores[(self.label2.Combinacion)-1]))
        self.Cargar_Imagen(3, ruta_recurso(self.colores[(self.label3.Combinacion)-1]))
        self.Cargar_Imagen(4, ruta_recurso(self.colores[(self.label4.Combinacion)-1]))

    def Cargar_Imagen(self, Indice: int, Imagen: str):
        if (Indice == 1):
            self.label1.setPixmap(QPixmap(Imagen))
        elif (Indice == 2):
            self.label2.setPixmap(QPixmap(Imagen))
        elif (Indice == 3):
            self.label3.setPixmap(QPixmap(Imagen))
        elif (Indice == 4):
            self.label4.setPixmap(QPixmap(Imagen))

    def S_Cargar_Imagen(self, **kwargs):
        self.label1.setPixmap(QPixmap(kwargs.get("uno", ruta_recurso("Vacio.png"))))
        self.label2.setPixmap(QPixmap(kwargs.get("dos", ruta_recurso("Vacio.png"))))
        self.label3.setPixmap(QPixmap(kwargs.get("tres", ruta_recurso("Vacio.png"))))
        self.label4.setPixmap(QPixmap(kwargs.get("cuatro", ruta_recurso("Vacio.png"))))

    def __init__(self, parent=None):
        super().__init__(parent)

        self.label1 = ZocaloLabel()
        self.label2 = ZocaloLabel()
        self.label3 = ZocaloLabel()
        self.label4 = ZocaloLabel()

        self.label1.Posicion = 1
        self.label2.Posicion = 2
        self.label3.Posicion = 3
        self.label4.Posicion = 4

        self.layout = QHBoxLayout(self)
        self.layout.setSpacing(10)
        self.layout.addWidget(self.label1)
        self.layout.addWidget(self.label2)
        self.layout.addWidget(self.label3)
        self.layout.addWidget(self.label4)

class ZocalosdeRespuesta(QWidget):
    def Cargar_Imagen(self, Indice: int, Imagen: str):
        if (Indice == 1):
            self.label1.setPixmap(QPixmap(Imagen))
        elif (Indice == 2):
            self.label2.setPixmap(QPixmap(Imagen))
        elif (Indice == 3):
            self.label3.setPixmap(QPixmap(Imagen))
        elif (Indice == 4):
            self.label4.setPixmap(QPixmap(Imagen))

    def __init__(self, parent=None):
        super().__init__(parent)

        self.label1 = QLabel()
        self.label2 = QLabel()
        self.label3 = QLabel()
        self.label4 = QLabel()

        layout = QHBoxLayout(self)
        layout.setSpacing(10)
        layout.addWidget(self.label1)
        layout.addWidget(self.label2)
        layout.addWidget(self.label3)
        layout.addWidget(self.label4)

if __name__ == "__main__":
    app = QApplication([])
    window = Principal()
    window.show()
    sys.exit(app.exec())
