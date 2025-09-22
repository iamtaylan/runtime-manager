import sys
import psutil
import GPUtil
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QProgressBar
from PyQt5.QtCore import QTimer

class SystemMonitor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.initUI()

        # Timer kurulumunu yap
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_usage)
        self.timer.start(1000)  # 1 saniyede bir güncelle

    def initUI(self):
        # Arayüz bileşenleri
        self.cpu_bar = QProgressBar(self)
        self.gpu_bar = QProgressBar(self)

        layout = QVBoxLayout()
        layout.addWidget(self.cpu_bar)
        layout.addWidget(self.gpu_bar)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # Pencere başlığı ve boyutlarını ayarla
        self.setWindowTitle('System Monitor')
        self.setGeometry(100, 100, 300, 200)

    def update_usage(self):
        # CPU kullanımını al
        cpu_usage = psutil.cpu_percent()
        self.cpu_bar.setValue(int(cpu_usage))

        # GPU kullanımını al (ilk GPU için)
        gpus = GPUtil.getGPUs()
        if gpus:
            gpu_usage = gpus[0].load * 100  # GPUtil load değerini [0, 1] arasında verir, %'ye çevirmek için 100 ile çarpıyoruz.
            self.gpu_bar.setValue(int(gpu_usage))
        else:
            self.gpu_bar.setValue(0)  # Eğer GPU bulunmazsa 0 göster

if __name__ == '__main__':
    app = QApplication(sys.argv)
    monitor = SystemMonitor()
    monitor.show()
    sys.exit(app.exec_())
