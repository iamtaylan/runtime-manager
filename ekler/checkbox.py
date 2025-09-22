import sys
import subprocess
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QCheckBox
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ROS Launch Controller")
        self.setGeometry(100, 100, 300, 200)

        # Checkbox'lar için process'leri saklayacak
        self.process1 = None
        self.process2 = None
        self.process3 = None

        layout = QVBoxLayout()

        # İlk checkbox
        self.checkbox1 = QCheckBox("Launch 1")
        self.checkbox1.stateChanged.connect(self.toggle_launch1)
        layout.addWidget(self.checkbox1)

        # İkinci checkbox
        self.checkbox2 = QCheckBox("Launch 2")
        self.checkbox2.stateChanged.connect(self.toggle_launch2)
        layout.addWidget(self.checkbox2)

        # Üçüncü checkbox
        self.checkbox3 = QCheckBox("Launch 3")
        self.checkbox3.stateChanged.connect(self.toggle_launch3)
        layout.addWidget(self.checkbox3)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def toggle_launch1(self, state):
        if state == Qt.Checked:
            # İlk launch dosyasını yeni bir terminalde çalıştır
            self.process1 = subprocess.Popen(["xterm", "-e", "roslaunch object_map wayarea2grid_lanelet2.launch"])
        else:
            # İlk launch dosyasını kapat
            if self.process1:
                self.process1.terminate()
                self.process1.wait()
                self.process1 = None

    def toggle_launch2(self, state):
        if state == Qt.Checked:
            # İkinci launch dosyasını yeni bir terminalde çalıştır
            self.process2 = subprocess.Popen(["xterm", "-e", "roslaunch lidar_detection filter.launch"])

        else:
            # İkinci launch dosyasını kapat
            if self.process2:
                self.process2.terminate()
                self.process2.wait()
                self.process2 = None

    def toggle_launch3(self, state):
        if state == Qt.Checked:
            # Üçüncü launch dosyasını yeni bir terminalde çalıştır
            self.process3 = subprocess.Popen(["xterm", "-e", "roslaunch lidar_euclidean_cluster_detect lidar_euclidean_cluster_detect.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.process3:
                self.process3.terminate()
                self.process3.wait()
                self.process3 = None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
