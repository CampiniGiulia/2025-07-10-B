import datetime

import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self.categoria = None
        self.grafoCreato = False
        self.endNode = None
        self.startNode = None

    def fillDDCategories(self):
        categorie = self._model.getCategories()
        categorieOPT = list(map(lambda x: ft.dropdown.Option(data=x, text=x.category_name, on_click=self.readDDCategories), categorie))
        self._view._ddcategory.options=categorieOPT

    def readDDCategories(self, e):
        if e.control.data is None:
            self.categoria = None
        else:
            self.categoria = e.control.data
        print(self.categoria)

    def handleCreaGrafo(self, e):
        if self.categoria is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare una categoria dal meno", color="red"))
            self._view.update_page()
            return
        if self._view._dp1.value is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare una data di inzio", color="red"))
            self._view.update_page()
            return
        if self._view._dp2.value is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare una data di fine", color="red"))
            self._view.update_page()
            return
        if self._view._dp1.value > self._view._dp2.value:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare un range ammissibile", color="red"))
            self._view.update_page()
            return
        self._model.buildGraph(self._view._dp1.value, self._view._dp2.value, self.categoria)
        self.grafoCreato = True
        self.fillDDNodi()
        nodi, archi = self._model.getDetails()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Date selezionate: "))
        self._view.txt_result.controls.append(ft.Text(f"Start date: {self._view._dp1.value}"))
        self._view.txt_result.controls.append(ft.Text(f"End date: {self._view._dp2.value}"))
        self._view.txt_result.controls.append(ft.Text("Grafo Creato correttamente: "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {nodi} "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {archi} "))
        self._view.update_page()

    def handleBestProdotti(self, e):
        if self.grafoCreato is False:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Costruire prima il grafo", color="red"))
            self._view.update_page()
            return
        topProdotti = self._model.getTopProdotti()
        self._view.txt_result.controls.append(ft.Text("I 5 prodotti più venduti sono: "))
        for p in topProdotti:
            self._view.txt_result.controls.append(ft.Text(f"{p[0].product_name} con score {p[1]} "))
        self._view.update_page()

    def fillDDNodi(self):
        nodi = self._model.getNodi()
        nodiOPT1 = list(map(lambda x: ft.dropdown.Option(data=x, text=x.product_name, on_click=self.readNodoStart), nodi))
        nodiOPT2 = list(
            map(lambda x: ft.dropdown.Option(data=x, text=x.product_name, on_click=self.readNodoEnd), nodi))
        self._view._ddProdStart.options= nodiOPT1
        self._view._ddProdEnd.options= nodiOPT2

    def readNodoStart(self, e):
        if e.control.data is None:
            self.startNode = None
        else:
            self.startNode = e.control.data
        print(self.startNode)

    def readNodoEnd(self, e):
        if e.control.data is None:
            self.endNode = None
        else:
            self.endNode = e.control.data
        print(self.endNode)

    def handleCercaCammino(self, e):
        if self.grafoCreato is False:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Costruire prima il grafo", color="red"))
            self._view.update_page()
            return
        if self.startNode is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare un nodo di partenza", color="red"))
            self._view.update_page()
            return
        if self.endNode is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare un nodo di destinazione", color="red"))
            self._view.update_page()
            return
        if self._view._txtInLun.value == "":
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare un valore per la lunghezza", color="red"))
            self._view.update_page()
            return
        try:
            val = int(self._view._txtInLun.value)
        except ValueError:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Selezionare un valore numerico intero per la lunghezza", color="red"))
            self._view.update_page()
            return
        percorso, score = self._model.getPercorso(self.startNode, self.endNode, val)
        self._view.txt_result.controls.append(
            ft.Text(f"Percorso migliore con score {score}"))
        for n in percorso:
            self._view.txt_result.controls.append(
                ft.Text(f"{n.product_name}"))
        self._view.update_page()



    def setDates(self):
        first, last = self._model.getDateRange()

        self._view._dp1.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp1.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp1.current_date = datetime.date(first.year, first.month, first.day)

        self._view._dp2.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp2.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp2.current_date = datetime.date(last.year, last.month, last.day)
