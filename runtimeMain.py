import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtQuickWidgets import *
from PyQt5.QtCore import *
#import folium # pip install folium
from runtimeUi import *
import subprocess
import xml.etree.ElementTree as ET
import threading
import time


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
            for param_elem in root.findall(f".//arg[@name='{param}']"):
                param_elem.set('default', value)

        # Güncellenmiş dosyayı kaydediyoruz
        tree.write(self.launch_file_path, encoding="utf-8", xml_declaration=True)

class ParamEditorValue(QDialog):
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
            for param_elem in root.findall(f".//arg[@name='{param}']"):
                param_elem.set('value', value)

        # Güncellenmiş dosyayı kaydediyoruz
        tree.write(self.launch_file_path, encoding="utf-8", xml_declaration=True)


class ParamEditorParamValue(QDialog):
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
        
class MainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 16x16, 32x32, 64x64 boyutlarında farklı ikonlar ekleyin
        icon = QIcon()
        icon.addFile('/home/aiset/aiset_ws/src/external/runtimeManager/img/aisetLogo16.png', size=QtCore.QSize(16, 16))
        icon.addFile('/home/aiset/aiset_ws/src/external/runtimeManager/img/aisetLogo32.png', size=QtCore.QSize(32, 32))
        icon.addFile('/home/aiset/aiset_ws/src/external/runtimeManager/img/aisetLogo64.png', size=QtCore.QSize(64, 64))

        # İkonu pencereye ayarla
        self.setWindowIcon(icon)

        self.processFilter = None
        self.processWay = None
        self.processEuclidean = None  
        self.processServiceC = None
        self.processTrackerW = None   
        self.processPurePure = None   
        self.processRoutePlanner = None   
        self.processVelocityC = None   
        self.processVelocityP = None   
        self.processLocal = None   
        self.processPercep = None   
        self.processVisu = None   
        self.processTf = None   
        self.processHdlGlobal = None   
        self.processXsens = None   
        self.processTisCam = None   
        self.processVLP16 = None  
        self.processbtDeneme = None  
        self.processlightS = None  
        self.processyoloD = None  
        self.processStm32 = None  


        # LAUNCH
        self.ui.revoltRef.clicked.connect(self.clickerRevolt)
        self.ui.revoltLaunch.clicked.connect(self.run_fileRevolt)
        self.ui.localRef.clicked.connect(self.clickerLocal)
        self.ui.localLaunch.clicked.connect(self.run_fileLocal)
        self.ui.planRef.clicked.connect(self.clickerPlanning)
        self.ui.planLaunch.clicked.connect(self.run_filePlanning)
        self.ui.visualizationRef.clicked.connect(self.clickerVisualization)
        self.ui.visualizationLaunch.clicked.connect(self.run_fileVisualization)
        self.ui.joystickRef.clicked.connect(self.clickerJoystick)
        self.ui.joystickLaunch.clicked.connect(self.run_fileJoystcik)
        self.ui.Stm32Ref.clicked.connect(self.clickerStm32)
        self.ui.Stm32Launch.clicked.connect(self.run_fileStm32)
        self.ui.driverRef.clicked.connect(self.clickerDriver)
        self.ui.driverLaunch.clicked.connect(self.run_fileDriver)
        self.ui.percepRef.clicked.connect(self.clickerPerception)
        self.ui.percepLaunch.clicked.connect(self.run_filePerception)


        # CONTROL
            # perception 
        self.ui.filter_checkbox.stateChanged.connect(self.filterCheckboxChange)
        self.ui.wayarea2grid_checkbox.stateChanged.connect(self.wayarea2gridCheckboxChange)
        self.ui.lidar_euclidean_cluster_detect_checkbox.stateChanged.connect(self.lidareuclideanCheckboxChange)
        self.ui.services_client_checkbox.stateChanged.connect(self.serviceclientCheckboxChange)
        self.ui.tracker_with_cloud_checkbox.stateChanged.connect(self.trackerwithcloudCheckboxChange)
        self.ui.filter_params_button.clicked.connect(self.open_file_dialog_filter)
        self.ui.wayarea2grid_params_button.clicked.connect(self.open_file_dialog_way_area2grid)
        self.ui.services_client_params_button.clicked.connect(self.open_file_dialog_services_client)
        self.ui.tracker_with_cloud_params_button.clicked.connect(self.open_file_dialog_tracker)
        self.ui.lidar_euclidean_cluster_detect_params_button.clicked.connect(self.open_file_dialog_lidar_euclidean)

            # planning
        self.ui.pursuit_checkbox.stateChanged.connect(self.purePursuitCheckboxChange)
        self.ui.route_planner_checkbox.stateChanged.connect(self.routePlannerCheckboxChange)
        self.ui.bt_full_deneme_checkbox.stateChanged.connect(self.btDenemeCheckboxChange)
        self.ui.light_status_checkbox.stateChanged.connect(self.lightSCheckboxChange)
        self.ui.yolo_decision_creater_checkbox.stateChanged.connect(self.yoloDCheckboxChange)
        self.ui.velocity_fusion_checkbox.stateChanged.connect(self.velocityCalculatorCheckboxChange)
        self.ui.velocity_planner_checkbox.stateChanged.connect(self.velocityPlannerCheckboxChange)
        self.ui.lexi_local_planner_checkbox.stateChanged.connect(self.lexiLocalCheckboxChange)
        self.ui.stm32_checkbox.stateChanged.connect(self.baglantiStm32CheckboxChange)


        self.ui.pursuit_params_button.clicked.connect(self.open_file_dialog_pure_pursuit)
        self.ui.route_planner_params_button.clicked.connect(self.open_file_dialog_route_planner)
        self.ui.bt_full_deneme_button.clicked.connect(self.open_file_dialog_bt)
        self.ui.light_status_button.clicked.connect(self.open_file_dialog_light)
        #yolo
        self.ui.stm32_params_button.clicked.connect(self.open_file_dialog_baglanti)
        self.ui.velocity_fusion_params_button.clicked.connect(self.open_file_dialog_velocity_calculater)
        self.ui.velocity_planner_params_button.clicked.connect(self.open_file_dialog_velocity_planner)
        self.ui.lexi_local_planner_params_button.clicked.connect(self.open_file_dialog_lexi_local)

            #revolt
        self.ui.revolt_localization_checkbox.stateChanged.connect(self.localizationCheckboxChange)
        self.ui.revolt_perception_checkbox.stateChanged.connect(self.perceptionCheckboxChange)
        self.ui.revolt_visualization_checkbox.stateChanged.connect(self.visualizationCheckboxChange)
        self.ui.revolt_tf_checkbox.stateChanged.connect(self.tfCheckboxChange)

        self.ui.revolt_localization_params_button.clicked.connect(self.open_file_dialog_localization)
        self.ui.revolt_perception_params_button.clicked.connect(self.open_file_dialog_perception)
        self.ui.revolt_visualization_params_button.clicked.connect(self.open_file_dialog_visualization)
        self.ui.revolt_tf_params_button.clicked.connect(self.open_file_dialog_tf)

            #localization
        self.ui.hdl_global_checkbox.stateChanged.connect(self.hdlglobalCheckboxChange)
        self.ui.hdl_global_params_button.clicked.connect(self.open_file_dialog_hdl_global)

            #drivers
        self.ui.xsens_checkbox.stateChanged.connect(self.xsensCheckboxChange)
        self.ui.tis_camera_checkbox.stateChanged.connect(self.tisCameraCheckboxChange)
        self.ui.VLP16_points_checkbox.stateChanged.connect(self.VLP16CheckboxChange)

        self.ui.xsens_params_button.clicked.connect(self.open_file_dialog_xsens)
        self.ui.tis_camera_params_button.clicked.connect(self.open_file_dialog_tiscamera)
        self.ui.VLP16_points_params_button.clicked.connect(self.open_file_dialog_velodyne)

        # RVIZ AND ROSCORE
        self.ui.rviz_button.clicked.connect(self.open_rviz)
        self.ui.roscore_button.clicked.connect(self.open_roscore)

        # TOPIC
        self.ui.view_topic_button.clicked.connect(self.topicViewButton)
        self.ui.topic_button.clicked.connect(self.altTopicViewButton)

        #YOL BULMA
        self.revolt_path = self.get_file_path("revolt", "launch/revolt.launch")
        self.ui.revoltLabel.setText(self.revolt_path)

        self.local_path = self.get_file_path("revolt", "launch/localization.launch")
        self.ui.localLabel.setText(self.local_path)

        self.planning_path = self.get_file_path("revolt", "launch/planning.launch")
        self.ui.planLabel.setText(self.planning_path)

        self.driver_path = self.get_file_path("revolt", "launch/driver.launch")
        self.ui.driverLabel.setText(self.driver_path)

        self.visualization_path = self.get_file_path("revolt", "launch/visualization.launch")
        self.ui.visualizationLabel.setText(self.visualization_path)
        
        self.perception_path = self.get_file_path("revolt", "launch/perception.launch")
        self.ui.percepLabel.setText(self.perception_path)

        self.joystick_path = self.get_file_path("stm32_ros_communication", "launch/joystick.launch")
        self.ui.joystickLabel.setText(self.joystick_path)

        self.Stm32_path = self.get_file_path("stm32_ros_communication", "launch/baglanti.launch")
        self.ui.Stm32Label.setText(self.Stm32_path)


    # YOL BULMA

    def get_file_path(self, package_name, file_name):
        try:
            # rospack komutunu kullanarak paketin yolunu bul
            package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
            if not package_path:
                raise ValueError("Paket bulunamadı.")
            
            # Dosya yolunu oluştur
            self.file_path = f"{package_path}/{file_name}"
            return self.file_path

        except subprocess.CalledProcessError as e:
            print(f"Komut çalıştırılırken hata oluştu: {e}")
        except ValueError as e:
            print(e)


    ################################################
    #                 LAUNCH PAGE                  #
    ################################################
    
    def clickerRevolt(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.revoltLabel.setText(fname[0])
    
    def run_fileRevolt(self):
        launch_file_path = self.ui.revoltLabel.text()
        self.commandRevolt = "roslaunch " + launch_file_path + ";exec bash"
        self.commandRevolt2 = "roslaunch revolt revolt.launch; exec bash"
        if launch_file_path:
            try:
                self.runRevolt = ['xterm', '-e', self.commandRevolt2]
                process = subprocess.Popen(self.runRevolt, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")

        else:
            print("Lütfen bir launch dosyası seçin.")


    def clickerLocal(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.localLabel.setText(fname[0])
    
    def run_fileLocal(self):
        self.ui.localLabel.setText(self.local_path)
        launch_file_path = self.ui.localLabel.text()
        self.commandLocal = "roslaunch " + launch_file_path + ";exec bash"
        self.commandLocal2 = "roslaunch revolt localization.launch; exec bash"
        if launch_file_path:
            try:
                self.runLocal = ['xterm', '-e', self.commandLocal]
                process = subprocess.Popen(self.runLocal, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")
        else:
            print("Lütfen bir launch dosyası seçin.")
        

    def clickerPlanning(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.planLabel.setText(fname[0])
    
    def run_filePlanning(self):
        default_launch_file_path = self.ui.planLabel.setText(self.planning_path)
        launch_file_path = self.ui.planLabel.text()
        self.commandPlanning = "roslaunch " + launch_file_path + ";exec bash"
        self.commandPlanning2 = "roslaunch revolt planning.launch; exec bash"
        if launch_file_path:
            try:
                self.runPlanning = ['xterm', '-e', self.commandPlanning]
                process = subprocess.Popen(self.runPlanning, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")
        else:
            print("Lütfen bir launch dosyası seçin.")


    def clickerVisualization(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.visualizationLabel.setText(fname[0])
    
    def run_fileVisualization(self):
        default_launch_file_path = self.ui.visualizationLabel.setText(self.visualization_path)
        launch_file_path = self.ui.visualizationLabel.text()
        self.commandVisualization = "roslaunch " + launch_file_path + ";exec bash"
        self.commandVisualization2 = "roslaunch revolt visualization.launch; exec bash" 
        if launch_file_path:
            try:
                self.runVisualization = ['xterm', '-e', self.commandVisualization]
                process = subprocess.Popen(self.runVisualization, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")
        else:
            print("Lütfen bir launch dosyası seçin.")



    def clickerJoystick(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.joystickLabel.setText(fname[0])
    
    def run_fileJoystcik(self):
        default_launch_file_path = self.ui.joystickLabel.setText(self.joystick_path)
        launch_file_path = self.ui.joystickLabel.text()
        self.commandJoystick = "roslaunch " + launch_file_path + ";exec bash"
        subprocess.run(["sudo", "chmod", "777", "/dev/ttyUSB1"])
        self.commandJoystick2 = "roslaunch stm32_ros_communication joystick.launch; exec bash" 
        if launch_file_path:
            try:
                self.runJoystick = ['xterm', '-e', self.commandJoystick]
                process = subprocess.Popen(self.runJoystick, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")
        else:
            print("Lütfen bir launch dosyası seçin.")


    def clickerStm32(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.Stm32Label.setText(fname[0])
    
    def run_fileStm32(self):
        default_launch_file_path = self.ui.Stm32Label.setText(self.Stm32_path)
        launch_file_path = self.ui.Stm32Label.text()
        self.commandStm32 = "roslaunch " + launch_file_path + ";exec bash"
        subprocess.run(["sudo", "chmod", "777", "/dev/ttyUSB0"])
        self.commandStm32_2 = "roslaunch stm32_ros_communication baglanti.launch; exec bash"
        if launch_file_path:
            try:
                self.runStm32 = ['xterm', '-e', self.commandStm32]              
                process = subprocess.Popen(self.runStm32, stdout=subprocess.PIPE)
                #subprocess.Popen(["roslaunch", launch_file_path])
            except Exception as e:
                print(f"Hata: {e}")
        else:
            print("Lütfen bir launch dosyası seçin.")

    def clickerDriver(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.driverLabel.setText(fname[0])
    
    def run_fileDriver(self):
        launch_file_path = self.ui.driverLabel.text()
        self.commandDriver = "roslaunch " + launch_file_path + ";exec bash"
        self.commandDriver2 = "roslaunch revolt driver.launch; exec bash"
        if launch_file_path:
            self.runDriver = ['xterm', '-e', self.commandDriver]
            process = subprocess.Popen(self.runDriver, stdout=subprocess.PIPE)
            #subprocess.Popen(["roslaunch", launch_file_path])

        else:
            print("Lütfen bir launch dosyası seçin.")

    def clickerPerception(self):
        fname = QFileDialog.getOpenFileName(self, "Open File", "", "All Files (*);;Launch Files (*.launch)")
        if fname:
            self.ui.percepLabel.setText(fname[0])
    
    def run_filePerception(self):
        launch_file_path = self.ui.percepLabel.text()
        self.commandPercep = "roslaunch " + launch_file_path + ";exec bash"
        self.commandPercep2 = "roslaunch revolt perception.launch; exec bash"
        if launch_file_path:
            self.runPercep = ['xterm', '-e', self.commandPercep]
            process = subprocess.Popen(self.runPercep, stdout=subprocess.PIPE)
            #subprocess.Popen(["roslaunch", launch_file_path])

        else:
            print("Lütfen bir launch dosyası seçin.")



    ################################################
    #                 CONTROL PAGE                 #
    ################################################

    #RVIZ
    def open_rviz(self):
        self.commandRviz = "rviz"
        if self.commandRviz:
            self.runRviz = ['gnome-terminal', '--', 'bash', '-c', self.commandRviz]
            process = subprocess.Popen(self.runRviz, stdout=subprocess.PIPE)

    def open_roscore(self):
        self.commandRoscore = "roscore"
        if self.commandRoscore:
            self.runRoscore = ['gnome-terminal', '--', 'bash', '-c', self.commandRoscore]
            process = subprocess.Popen(self.runRoscore, stdout=subprocess.PIPE)

    #PERCEPTION
    def filterCheckboxChange(self, state):
        if state == Qt.Checked:
            # İkinci launch dosyasını yeni bir terminalde çalıştır
            self.processFilter = subprocess.Popen(["xterm", "-e", "roslaunch lidar_detection filter.launch"])

        else:
            # İkinci launch dosyasını kapat
            if self.processFilter:
                self.processFilter.terminate()
                self.processFilter.wait()
                self.processFilter = None

    def wayarea2gridCheckboxChange(self, state):
        if self.ui.wayarea2grid_checkbox.isChecked():
            self.processWay = subprocess.Popen(["xterm", "-e", "roslaunch object_map wayarea2grid_lanelet2.launch"])
        else:
            if self.processWay:
                self.processWay.terminate()
                self.processWay.wait()
                self.processWay = None

    def lidareuclideanCheckboxChange(self, state):
        if state == Qt.Checked:
            # Üçüncü launch dosyasını yeni bir terminalde çalıştır
            self.processEuclidean = subprocess.Popen(["xterm", "-e", "roslaunch lidar_euclidean_cluster_detect lidar_euclidean_cluster_detect.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processEuclidean:
                self.processEuclidean.terminate()
                self.processEuclidean.wait()
                self.processEuclidean = None  

    def serviceclientCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processServiceC = subprocess.Popen(["xterm", "-e", "roslaunch lidar_detection services_client.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processServiceC:
                self.processServiceC.terminate()
                self.processServiceC.wait()
                self.processServiceC = None   

    def trackerwithcloudCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processTrackerW = subprocess.Popen(["xterm", "-e", "roslaunch ultralytics_ros tracker_with_cloud.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processTrackerW:
                self.processTrackerW.terminate()
                self.processTrackerW.wait()
                self.processTrackerW = None   

    # PLANNING
    def purePursuitCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processPurePure = subprocess.Popen(["xterm", "-e", "roslaunch pure_pursuit pure_pursuit.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processPurePure:
                self.processPurePure.terminate()
                self.processPurePure.wait()
                self.processPurePure = None   

    def routePlannerCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processRoutePlanner = subprocess.Popen(["xterm", "-e", "roslaunch route_planner_ll2 route_planner_ll2_wayp.launch"])
        else:
            if self.processRoutePlanner:
                self.processRoutePlanner.terminate()
                self.processRoutePlanner.wait()
                self.processRoutePlanner = None   
    
    def btDenemeCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processbtDeneme = subprocess.Popen(["xterm", "-e", "roslaunch bt_behaviour_planner bt_full_deneme.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processbtDeneme:
                self.processbtDeneme.terminate()
                self.processbtDeneme.wait()
                self.processbtDeneme = None 

    def lightSCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processlightS = subprocess.Popen(["xterm", "-e", "rosrun ultralytics_ros light_status_bb"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processlightS:
                self.processlightS.terminate()
                self.processlightS.wait()
                self.processlightS = None 

    def baglantiStm32CheckboxChange(self, state):
        if state == Qt.Checked:
            # İzinleri ayarla
            subprocess.run(["sudo", "chmod", "777", "/dev/ttyUSB0"])
            self.processStm32 = subprocess.Popen(["xterm", "-e", "roslaunch stm32_ros_communication baglanti.launch"])
            #self.processStm32 = subprocess.Popen(["xterm", "-e", "roslaunch stm32_ros_communication baglanti.launch"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processStm32:
                self.processStm32.terminate()
                self.processStm32.wait()
                self.processStm32 = None   
                
    def yoloDCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processyoloD = subprocess.Popen(["xterm", "-e", "rosrun yolo_decision_creater yolo_decision_creater"])
        else:
            # Üçüncü launch dosyasını kapat
            if self.processyoloD:
                self.processyoloD.terminate()
                self.processyoloD.wait()
                self.processyoloD = None 

    def velocityCalculatorCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processVelocityC = subprocess.Popen(["xterm", "-e", "roslaunch velocity_calculator velocity_fusion.launch"])
        else:
            if self.processVelocityC:
                self.processVelocityC.terminate()
                self.processVelocityC.wait()
                self.processVelocityC = None    

    def velocityPlannerCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processVelocityP = subprocess.Popen(["xterm", "-e", "roslaunch velocity_planner velocity_planner_wayp.launch"])
        else:
            if self.processVelocityP:
                self.processVelocityP.terminate()
                self.processVelocityP.wait()
                self.processVelocityP = None   

    def lexiLocalCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processVelocityp = subprocess.Popen(["xterm", "-e", "roslaunch lexi_local_planner lexi_local_planner.launch"])
        else:
            if self.processVelocityP:
                self.processVelocityP.terminate()
                self.processVelocityP.wait()
                self.processVelocityP = None   

    #REVOLT
    def localizationCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processLocal = subprocess.Popen(["xterm", "-e", "roslaunch revolt localization.launch"])
        else:
            if self.processLocal:
                self.processLocal.terminate()
                self.processLocal.wait()
                self.processLocal = None   

    def perceptionCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processPercep = subprocess.Popen(["xterm", "-e", "roslaunch revolt perception.launch"])
        else:
            if self.processPercep:
                self.processPercep.terminate()
                self.processPercep.wait()
                self.processPercep = None   

    def visualizationCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processVisu = subprocess.Popen(["xterm", "-e", "roslaunch revolt visualization.launch"])
        else:
            if self.processVisu:
                self.processVisu.terminate()
                self.processVisu.wait()
                self.processVisu = None   

    def tfCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processTf = subprocess.Popen(["xterm", "-e", "roslaunch revolt tf.launch"])
        else:
            if self.processTf:
                self.processTf.terminate()
                self.processTf.wait()
                self.processTf = None   

    #LOCALIZATION
    def hdlglobalCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processHdlGlobal = subprocess.Popen(["xterm", "-e", "roslaunch hdl_global_localization hdl_global_localization.launch"])
        else:
            if self.processHdlGlobal:
                self.processHdlGlobal.terminate()
                self.processHdlGlobal.wait()
                self.processHdlGlobal = None   

    #DRIVERS
    def xsensCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processXsens = subprocess.Popen(["xterm", "-e", "roslaunch xsens_driver xsens_driver.launch"])
        else:
            if self.processXsens:
                self.processXsens.terminate()
                self.processXsens.wait()
                self.processXsens = None   

    def tisCameraCheckboxChange(self, state):
        if state == Qt.Checked:
            self.processTisCam = subprocess.Popen(["xterm", "-e", "roslaunch tis_camera_driver tis_camera.launch"])
        else:
            if self.processTisCam:
                self.processTisCam.terminate()
                self.processTisCam.wait()
                self.processTisCam = None   

    def VLP16CheckboxChange(self, state):
        if state == Qt.Checked:
            self.processVLP16 = subprocess.Popen(["xterm", "-e", "roslaunch velodyne_pointcloud VLP16_points.launch"])
        else:
            if self.processVLP16:
                self.processVLP16.terminate()
                self.processVLP16.wait()
                self.processVLP16 = None   


    ###############################################
    #               PARAMETRE ALMA                #
    ###############################################
    
    # PERCEPTION
    def open_file_dialog_tracker(self):
        package_name = "ultralytics_ros"
        file_name = "launch/tracker_with_cloud.launch"
        # rospack komutunu kullanarak paketin yolunu bul
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        # Dosya yolunu oluştur
        file_path = f"{package_path}/{file_name}"

        if file_path:
            # Parametreleri yükleyip düzenleyici penceresini açıyoruz
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_filter(self):
        package_name = "lidar_detection"
        file_name = "launch/filters.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_way_area2grid(self):
        package_name = "object_map"
        file_name = "launch/wayarea2grid_lanelet2.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_services_client(self):
        package_name = "lidar_detection"
        file_name = "launch/services_client.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)


    def open_file_dialog_lidar_euclidean(self):
        package_name = "lidar_euclidean_cluster_detect"
        file_name = "launch/lidar_euclidean_cluster_detect.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)
    
    # PLANNING

#???????????????????????????????
    def open_file_dialog_pure_pursuit(self):
        package_name = "pure_pursuit"
        file_name = "/launch/pure_pursuit.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)

    def open_file_dialog_baglanti(self):
        package_name = "stm32_ros_communication"
        file_name = "/launch/baglanti.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_param_value(file_path)
            if param_dict:
                self.open_param_editor_param_value(param_dict, file_path)

#???????????????????????????????
    def open_file_dialog_route_planner(self):
        package_name = "route_planner_ll2"
        file_name = "launch/route_planner_ll2_wayp.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)
                
                
    """
    def open_file_dialog_yolo(self):
        package_name = "yolo_decision_creator"
        file_name = "/launch/pure_pursuit.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)
          
    """      
    def open_file_dialog_bt(self):
        package_name = "bt_behaviour_planner"
        file_name = "/launch/bt_full_deneme.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_param_value(file_path)
            if param_dict:
                self.open_param_editor_param_value(param_dict, file_path)
   
    def open_file_dialog_light(self):
        package_name = "ultralytics_ros"
        file_name = "/launch/light_status.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_param_value(file_path)
            if param_dict:
                self.open_param_editor_param_value(param_dict, file_path)
    """                  
    
    def open_file_dialog_baglanti(self):
        package_name = "pure_pursuit"
        file_name = "/launch/pure_pursuit.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"

        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)
                
    """
    
#??????????????????????????????? 
    def open_file_dialog_velocity_calculater(self):
        package_name = "velocity_calculator"
        file_name = "launch/velocity_fusion.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)

#???????????????????????????????
    def open_file_dialog_velocity_planner(self):
        package_name = "velocity_planner"
        file_name = "launch/velocity_planner_wayp.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)

#???????????????????????????????
    def open_file_dialog_lexi_local(self):
        package_name = "lexi_local_planner"
        file_name = "launch/lexi_local_planner.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)



    #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!#
    # REVOLT
    def open_file_dialog_localization(self):
        package_name = "revolt"
        
    #revolt/launch/localization.launch
        file_name = "launch/localization.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)
            
    def open_file_dialog_visualization(self):
        package_name = "revolt"
        file_name = "launch/visualization.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_perception(self):
        package_name = "revolt"
        file_name = "launch/perception.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_tf(self):
        package_name = "revolt"
        file_name = "launch/tf.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    #LOCALIZATON
    def open_file_dialog_hdl_global(self):
        package_name = "hdl_global_localization"
        file_name = "launch/hdl_global_localization.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    #DRIVERS
    def open_file_dialog_xsens(self):
        package_name = "xsens_driver"
        file_name = "/launch/xsens_driver.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    def open_file_dialog_tiscamera(self):
        package_name = "tis_camera_driver"
        file_name = "/launch/tis_camera.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch_value(file_path)
            if param_dict:
                self.open_param_editor_value(param_dict, file_path)

    def open_file_dialog_velodyne(self):
        package_name = "velodyne_pointcloud"
        file_name = "/launch/VLP16_points.launch"
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        file_path = f"{package_path}/{file_name}"
        if file_path:
            param_dict = self.load_params_from_launch(file_path)
            if param_dict:
                self.open_param_editor(param_dict, file_path)

    ######################################
    #             PARAM LOAD             #
    ######################################

    def load_params_from_launch(self, file_path):
        # Launch dosyasından parametreleri yüklüyoruz
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            param_dict = {}

            for param in root.findall(".//arg"):
                name = param.get('name')
                value = param.get('default')
                if name and value:
                    param_dict[name] = value

            return param_dict
        except ET.ParseError:
            print("Launch dosyası okunamadı.")
            return None
        
    def load_params_from_launch_value(self, file_path):
        # Launch dosyasından parametreleri yüklüyoruz
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            param_dict = {}

            for param in root.findall(".//arg"):
                name = param.get('name')
                value = param.get('value')
                if name and value:
                    param_dict[name] = value

            return param_dict
        except ET.ParseError:
            print("Launch dosyası okunamadı.")
            return None

    def load_params_from_launch_param_value(self, file_path):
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

    def open_param_editor_value(self, param_dict, file_path):
        # Parametre düzenleme penceresini açıyoruz
        dialog = ParamEditorValue(param_dict, file_path)
        dialog.exec_()

    def open_param_editor_param_value(self, param_dict, file_path):
        # Parametre düzenleme penceresini açıyoruz
        dialog = ParamEditorParamValue(param_dict, file_path)
        dialog.exec_()
        
    ################################################
    #                  TOPIC PAGE                  #
    ################################################

    def topicViewButton(self):
        rostopic_output = subprocess.check_output(["rostopic", "list"])
        self.ui.topicTextEdit.appendPlainText(rostopic_output.decode())

    def altTopicViewButton(self):
        rostopic_name = self.ui.topicLineEdit.text()
        # Thread oluştur ve çalıştır
        self.thread = threading.Thread(target=self.listen_to_topic, args=(rostopic_name,))
        self.thread.start()

    def listen_to_topic(self, rostopic_name):
        process = subprocess.Popen(["rostopic", "echo", rostopic_name], stdout=subprocess.PIPE)
        while True:
            output = process.stdout.readline()
            if output == b'':
                break
            if output:
                self.ui.altTopicTextEdit.appendPlainText(output.decode())
            time.sleep(0.1)  # Arayüzün çok sık güncellenmesini önlemek için



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()


    sys.exit(app.exec_())

