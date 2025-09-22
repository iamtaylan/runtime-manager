import subprocess

# İzinleri ayarla
subprocess.run(["sudo", "chmod", "777", "/dev/ttyUSB0"])

# ROS launch dosyasını çalıştır
processStm32 = subprocess.Popen(["xterm", "-e", "roslaunch stm32_ros_communication baglanti.launch"])
