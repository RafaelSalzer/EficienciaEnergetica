from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.list import OneLineListItem

class MainWidget(BoxLayout):
    def on_kv_post(self, base_widget):
        self.adicionar_potencias()

    def adicionar_potencias(self):
        # Acessa o MDList pelo ids do KV
        mdlist = self.ids.aparelhos

        aparelhos = {
            "Geladeira": 250,
            "Televisão": 150,
            "Micro-ondas": 1200,
            "Ventilador": 100,
            "Computador": 400,
            "Chuveiro elétrico": 5500,
            "Máquina de lavar": 500,
        }

        for nome, potencia in aparelhos.items():
            item = OneLineListItem(text=f"{nome} — {potencia} W")
            mdlist.add_widget(item)
