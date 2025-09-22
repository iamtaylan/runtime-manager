import sys
import os
import xml.etree.ElementTree as ET
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QFileDialog, QLineEdit, QLabel, QDialog, QFormLayout, QDialogButtonBox

class ParamEditor(QDialog):
    def __init__(self, param_dict, launch_file_path):
        super().__init__()

        self.param_dict = param_dict
        self.launch_file_path = launch_file_path
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Parameters Editor')
        
        layout = QFormLayout()

        # Her parametre için bir giriş alanı oluşturuyoruz
        self.param_edits = {}
        for param, value in self.param_dict.items():
            label = QLabel(param)
            line_edit = QLineEdit(value)
            layout.addRow(label, line_edit)
            self.param_edits[param] = line_edit

        # Kaydet ve İptal butonlarını ekliyoruz
        buttons = QDialogButtonBox(QDialogButtonBox.Save | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.save_params)
        buttons.rejected.connect(self.reject)
        
        layout.addWidget(buttons)
        self.setLayout(layout)

    def save_params(self):
        # Değiştirilen parametreleri alıyoruz
        for param, line_edit in self.param_edits.items():
            self.param_dict[param] = line_edit.text()

        # Parametreleri dosyaya yazıyoruz
        self.save_to_launch_file()

        # Dialog penceresini kapatıyoruz
        self.accept()

    def save_to_launch_file(self):
        tree = ET.parse(self.launch_file_path)
        root = tree.getroot()

        # Parametrelerin yeni değerlerini XML dosyasına yazıyoruz
        for param, value in self.param_dict.items():
            for param_elem in root.findall(f".//param[@name='{param}']"):
                param_elem.set('value', value)

        # Güncellenmiş dosyayı kaydediyoruz
        tree.write(self.launch_file_path, encoding="utf-8", xml_declaration=True)


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('ROS Launch Parametre Düzenleyici')

        # Buton ekliyoruz
        self.launch_button = QPushButton('ROS Launch Dosyası Seç ve Parametreleri Düzenle', self)
        self.launch_button.clicked.connect(self.open_file_dialog)

        # Layout ayarları
        layout = QVBoxLayout()
        layout.addWidget(self.launch_button)
        self.setLayout(layout)

        self.show()

    def open_file_dialog(self):
        # Dosya seçme penceresi açıyoruz
        options = QFileDialog.Options()
        options |= QFileDialog.ReadOnly
        file_path, _ = QFileDialog.getOpenFileName(self, "ROS Launch Dosyası Seç", "", "XML Files (*.launch);;All Files (*)", options=options)
        if file_path:
            # Parametreleri yükleyip düzenleyici penceresini açıyoruz
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def load_params_from_launch(self, file_path):
        # Launch dosyasından parametreleri yüklüyoruz
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            param_dict = {}

            for param in root.findall(".//param"):
                name = param.get('name')
                value = param.get('value')
                if name and value:
                    param_dict[name] = value

            return param_dict
        except ET.ParseError:
            print("Launch dosyası okunamadı.")
            return None

    def open_param_editor(self, param_dict, file_path):
        # Parametre düzenleme penceresini açıyoruz
        dialog = ParamEditor(param_dict, file_path)
        dialog.exec_()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyWindow()
    sys.exit(app.exec_())