{\rtf1\ansi\ansicpg950\cocoartf2580
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;\f1\fnil\fcharset136 PingFangTC-Regular;\f2\fnil\fcharset0 AppleColorEmoji;
}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx566\tx1133\tx1700\tx2267\tx2834\tx3401\tx3968\tx4535\tx5102\tx5669\tx6236\tx6803\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # -*- coding: utf-8 -*-\
\
import csv\
import os\
from kivy.app import App\
from kivy.uix.boxlayout import BoxLayout\
from kivy.uix.recycleview import RecycleView\
from kivy.uix.recycleview.views import RecycleDataViewBehavior\
from kivy.uix.button import Button\
from kivy.uix.label import Label\
from kivy.uix.textinput import TextInput\
from kivy.properties import BooleanProperty\
\
# ===== 
\f1 \'a5\'69\uc0\u28857 \u20987 \'a6\'43\'aa\'ed\u39033 
\f0  =====\
class SelectableLabel(RecycleDataViewBehavior, Label):\
    index = None\
    selected = BooleanProperty(False)\
\
    def refresh_view_attrs(self, rv, index, data):\
        self.index = index\
        return super().refresh_view_attrs(rv, index, data)\
\
    def on_touch_down(self, touch):\
        if super().on_touch_down(touch):\
            return True\
        if self.collide_point(*touch.pos):\
            self.parent.parent.select_item(self.index)\
            return True\
        return False\
\
\
class AccountingApp(App):\
\
    def build(self):\
        self.title = "
\f1 \'a4\'b5\'a4\'d1\'a7\'41\uc0\u36194 \'b3\'c2\'a4\'46\u21527 
\f0 "   # 
\f2 \uc0\u9989 
\f0  App
\f1 \uc0\u26631 \u39064 
\f0 \
\
        self.records = []\
        self.selected_index = None\
        self.data_file = "records.csv"\
\
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)\
\
        # ===== 
\f1 \uc0\u26631 \u39064 
\f0  =====\
        root.add_widget(Label(\
            text="
\f1 \'a4\'b5\'a4\'d1\'a7\'41\uc0\u36194 \'b3\'c2\'a4\'46\u21527 
\f0 ",\
            font_size=20,\
            size_hint_y=None,\
            height=50\
        ))\
\
        # ===== 
\f1 \uc0\u36755 \'a4\'4a\u21306 
\f0  =====\
        self.date_input = TextInput(hint_text="
\f1 \'a4\'e9\'b4\'c1\'a1\'5d\'a6\'70
\f0  2026-03-18
\f1 \'a1\'5e
\f0 ", size_hint_y=None, height=40)\
        self.expense_input = TextInput(hint_text="
\f1 \'a4\'e4\'a5\'58
\f0 ", size_hint_y=None, height=40)\
        self.income_input = TextInput(hint_text="
\f1 \'a6\'ac\'a4\'4a
\f0 ", size_hint_y=None, height=40)\
\
        root.add_widget(self.date_input)\
        root.add_widget(self.expense_input)\
        root.add_widget(self.income_input)\
\
        # ===== 
\f1 \'ab\'f6\uc0\u38062 
\f0  =====\
        btn_layout = BoxLayout(size_hint_y=None, height=50, spacing=5)\
\
        btn_add = Button(text="
\f1 \'b7\'73\'bc\'57
\f0 ")\
        btn_add.bind(on_press=self.add_record)\
\
        btn_update = Button(text="
\f1 \'a7\'f3\'b7\'73
\f0 ")\
        btn_update.bind(on_press=self.update_record)\
\
        btn_delete = Button(text="
\f1 \uc0\u21024 \'b0\'a3
\f0 ")\
        btn_delete.bind(on_press=self.delete_record)\
\
        btn_clear = Button(text="
\f1 \'b2\'4d\'aa\'c5
\f0 ")\
        btn_clear.bind(on_press=self.clear_inputs)\
\
        btn_layout.add_widget(btn_add)\
        btn_layout.add_widget(btn_update)\
        btn_layout.add_widget(btn_delete)\
        btn_layout.add_widget(btn_clear)\
\
        root.add_widget(btn_layout)\
\
        # ===== 
\f1 \'a7\'45\uc0\u39069 
\f0  =====\
        self.balance_label = Label(text="
\f1 \'a7\'45\uc0\u39069 
\f0 : 0", size_hint_y=None, height=40)\
        root.add_widget(self.balance_label)\
\
        # ===== 
\f1 \'a6\'43\'aa\'ed
\f0  =====\
        self.rv = RecycleView()\
        self.rv.viewclass = 'SelectableLabel'\
        root.add_widget(self.rv)\
\
        self.load_data()\
        return root\
\
    # ===== 
\f1 \uc0\u28857 \u20987 \u36873 \'a4\'a4
\f0  =====\
    def select_item(self, index):\
        self.selected_index = index\
        record = self.records[index]\
\
        self.date_input.text = record[0]\
        self.expense_input.text = str(record[1])\
        self.income_input.text = str(record[2])\
\
    # ===== 
\f1 \uc0\u35745 \'ba\'e2
\f0  =====\
    def recalc(self):\
        balance = 0\
        data = []\
\
        for r in self.records:\
            date, expense, income = r\
            balance = balance - expense + income\
\
            text = f"[b]\{date\}[/b]\\n
\f1 \'a4\'e4\'a5\'58
\f0 :\{expense\} 
\f1 \'a6\'ac\'a4\'4a
\f0 :\{income\}\\n
\f1 \'a7\'45\uc0\u39069 
\f0 :\{balance\}"\
\
            data.append(\{\
                'text': text,\
                'markup': True\
            \})\
\
        self.rv.data = data\
        self.balance_label.text = f"
\f1 \uc0\u24403 \'ab\'65\'a7\'45\u39069 
\f0 : \{balance\}"\
\
    # ===== 
\f1 \'bc\'57\uc0\u21024 \'a7\'ef
\f0  =====\
    def add_record(self, instance):\
        try:\
            date = self.date_input.text\
            expense = float(self.expense_input.text or 0)\
            income = float(self.income_input.text or 0)\
        except:\
            return\
\
        self.records.append([date, expense, income])\
        self.recalc()\
        self.save_data()\
        self.clear_inputs()\
\
    def update_record(self, instance):\
        if self.selected_index is None:\
            return\
\
        try:\
            date = self.date_input.text\
            expense = float(self.expense_input.text or 0)\
            income = float(self.income_input.text or 0)\
        except:\
            return\
\
        self.records[self.selected_index] = [date, expense, income]\
        self.recalc()\
        self.save_data()\
\
    def delete_record(self, instance):\
        if self.selected_index is None:\
            return\
\
        self.records.pop(self.selected_index)\
        self.selected_index = None\
        self.recalc()\
        self.save_data()\
        self.clear_inputs()\
\
    def clear_inputs(self, instance=None):\
        self.date_input.text = ""\
        self.expense_input.text = ""\
        self.income_input.text = ""\
        self.selected_index = None\
\
    # ===== 
\f1 \'a4\'e5\'a5\'f3
\f0  =====\
    def load_data(self):\
        if os.path.exists(self.data_file):\
            with open(self.data_file, "r", encoding="utf-8") as f:\
                reader = csv.reader(f)\
                for row in reader:\
                    self.records.append([row[0], float(row[1]), float(row[2])])\
        self.recalc()\
\
    def save_data(self):\
        with open(self.data_file, "w", newline="", encoding="utf-8") as f:\
            writer = csv.writer(f)\
            writer.writerows(self.records)\
\
\
if __name__ == "__main__":\
    AccountingApp().run()}