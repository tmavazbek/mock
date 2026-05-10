from PyQt5.QtWidgets import *
import json

class MyPyQt(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Task Manager Lite")
        self.setGeometry(700, 300, 500, 300)

        self.v_main_lay = QVBoxLayout()
        self.setStyleSheet("font-family: Arial; font-size: 14px;")

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Task nomi")
        self.v_main_lay.addWidget(self.task_input)

        self.status_input = QLineEdit()
        self.status_input.setPlaceholderText("Status (Done / Pending)")
        self.v_main_lay.addWidget(self.status_input)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Qidiruv")
        self.v_main_lay.addWidget(self.search_input)

        self.add_btn = QPushButton("Qo'shish")
        self.add_btn.clicked.connect(self.add_task)
        self.v_main_lay.addWidget(self.add_btn)
        
        self.search_btn = QPushButton("Qidirish")
        self.search_btn.clicked.connect(self.search_tasks)
        self.v_main_lay.addWidget(self.search_btn)

        self.total_btn = QPushButton("Umumiy son")
        self.total_btn.clicked.connect(self.show_total_tasks)
        self.v_main_lay.addWidget(self.total_btn)

        self.info_label = QLabel("Jami Tasklar: 0")
        self.v_main_lay.addWidget(self.info_label)

        self.setLayout(self.v_main_lay)

    def add_task(self):
        task = self.task_input.text()
        status = self.status_input.text()
        
        if task and status:
            if status.lower() not in ["done", "pending"]:
                QMessageBox.warning(self, "Xato", "Status faqat 'Done' yoki 'Pending' bo'lishi mumkin!")
                return
            
            if len(task) > 3:
                f = open("tasks.json", "r+", encoding="utf-8")
                data = json.load(f)
                info = {"task": task, 
                        "status": status}
                data.append(info)
                f.seek(0)
                json.dump(data, f, indent=4)
                f.close()
                QMessageBox.information(self, "OK", "Task muvaffaqiyatli qo'shildi!")
                self.task_input.clear()
                self.status_input.clear()
            else:
                QMessageBox.warning(self, "Xato", "Task nomi juda qisqa!")
                return
        else:
            QMessageBox.warning(self, "Xato", "Task name va status maydonlarini to‘ldiring!")

    def search_tasks(self):
        search_query = self.search_input.text().lower()
        if search_query:
            f = open("tasks.json")
            data = json.load(f)
            f.close()
            for i in data:
                if search_query == i["task"].lower():
                    QMessageBox.information(self, "Natija", f"""
Task: {i['task']}
Status: {i['status']}""")
                    break
            else:
                QMessageBox.critical(self, "Natija", "Topilmadi!")
        else:
            QMessageBox.warning(self, "Habar", "Qidiruvga so'z yozing!")

    def show_total_tasks(self):
        f = open("tasks.json", encoding="utf-8")
        data = json.load(f)
        f.close()
        self.info_label.clear()
        self.info_label.setText(f"Jami Tasklar: {len(data)}")
        QMessageBox.information(self, "Natija", f"Jami Tasklar: {len(data)}")
app = QApplication([])
win = MyPyQt()
win.show()
app.exec_()