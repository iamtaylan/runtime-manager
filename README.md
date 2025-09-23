# Runtime Manager (ROS GUI) – README

---

## 🇹🇷 Türkçe

### 1) Proje Özeti

**Runtime Manager**, ROS (Noetic) tabanlı otonom sistem yığınında sıklıkla kullanılan düğüm ve launch dosyalarını tek bir PyQt5 arayüzü üzerinden başlatıp durdurmanı, parametrelerini düzenlemeni ve bazı tanılama işlerini yapmanı sağlayan hafif bir masaüstü uygulamasıdır.

* **Launch merkezi**: `revolt`, `localization`, `planning`, `drivers`, `perception`, `visualization`, `joystick`, `stm32` için hazır butonlar.
* **Kontrol paneli**:

  * **Perception**: `lidar_detection` (filters, services\_client), `object_map` (wayarea2grid\_lanelet2), `lidar_euclidean_cluster_detect`, `ultralytics_ros` (tracker\_with\_cloud).
  * **Planning**: `pure_pursuit`, `route_planner_ll2`, `bt_behaviour_planner`, `ultralytics_ros` (light\_status), `velocity_calculator` (velocity\_fusion), `velocity_planner` (wayp), `lexi_local_planner`.
  * **Revolt**: `localization`, `perception`, `visualization`, `tf` ana launch’ları.
  * **Localization**: `hdl_global_localization`.
  * **Drivers**: `xsens_driver`, `tis_camera_driver`, `velodyne_pointcloud (VLP16_points)`.
* **Parametre düzenleme**: Launch/param dosyalarındaki `arg/param` değerlerini GUI’den değiştirip dosyaya yazabilirsin.
* **Topic görüntüleme**: Tüm topic’leri listeleme ve bir topic’i anlık dinleme.
* **Ek araçlar**: RViz/roscore kısayolları, (opsiyonel) CPU/GPU göstergeleri.

> Not: Bu uygulama, ilgili ROS paketlerinin senin catkin çalışma alanında mevcut ve **`source devel/setup.bash`** yapılmış olduğunu varsayar.

---

### 2) Hızlı Başlangıç

```bash
# (Önerilen) ROS Noetic – Ubuntu 20.04
# Catkin çalışma alanı örneği: ~/tetra_ws

# 1) Depoyu klonla
cd ~/tetra_ws/src/external
git clone https://github.com/iamtaylan/runtime-manager.git runtimeManager

# 2) Bağımlılıkları kur (APT önerilir)
sudo apt update
sudo apt install -y python3-pyqt5 xterm gnome-terminal
# ROS kurulumu ve ROS ortamını yüklemeyi unutma
# source /opt/ros/noetic/setup.bash

# 3) Workspace’i derle ve ortamı yükle
cd ~/tetra_ws
catkin_make  # veya catkin build
source devel/setup.bash

# 4) Uygulamayı çalıştır
cd src/external/runtimeManager
python3 runtimeMain.py
```

> **Wayland/GNOME** kullanıyorsan `gnome-terminal` zaten yüklüdür. Yoksa APT ile kur. `xterm` diğer tüm launch’ları ayrı terminalde açmak için kullanılır.

---

### 3) Sistem Gereksinimleri

* **OS**: Ubuntu 20.04 (ROS Noetic). Diğer sürümlerde PyQt5 ve ROS sürümleri eşlenmelidir.
* **ROS**: ROS1 (Noetic). İlgili paketlerin workspace’inde kurulmuş/derlenmiş olması gerekir:

  * perception: `lidar_detection`, `object_map`, `lidar_euclidean_cluster_detect`, `ultralytics_ros`
  * planning: `pure_pursuit`, `route_planner_ll2`, `bt_behaviour_planner`, `velocity_calculator`, `velocity_planner`, `lexi_local_planner`
  * base: `revolt` (toplu launch’lar), `hdl_global_localization`
  * drivers: `xsens_driver`, `tis_camera_driver`, `velodyne_pointcloud`
* **Uygulama bağımlılıkları**:

  * `python3-pyqt5` (veya `pip install pyqt5`)
  * `xterm`, `gnome-terminal`
  * (Opsiyonel) `psutil`, `GPUtil` – CPU/GPU barları için

> **İpucu:** Python paketlerini `pip3 install --user ...` ile kurmak, sistem Python’ını bozmadan ilerlemeni sağlar.

---

### 4) Kurulum Alternatifleri

#### A) APT + Doğrudan Çalıştırma (önerilen)

APT ile PyQt5/terminalleri kurup, repo dizininden `python3 runtimeMain.py` çalıştır.

#### B) Sanal Ortam (virtualenv/venv)

```bash
sudo apt install -y python3-venv xterm gnome-terminal
cd ~/tetra_ws/src/external/runtimeManager
python3 -m venv .venv
source .venv/bin/activate
pip install pyqt5 psutil GPUtil
python runtimeMain.py
```

#### C) ROS Paketi Olarak Entegrasyon

Bu projeyi bir ROS paketi içine koyup `rosrun` ile çağırmak istersen basit bir iskelet:

**package.xml** (özet)

```xml
<package format="2">
  <name>runtime_manager</name>
  <version>0.1.0</version>
  <description>ROS GUI runtime manager</description>
  <maintainer email="you@example.com">Your Name</maintainer>
  <license>MIT</license>
  <buildtool_depend>catkin</buildtool_depend>
  <exec_depend>rospy</exec_depend>
  <exec_depend>python3-pyqt5</exec_depend>
</package>
```

**CMakeLists.txt** (özet)

```cmake
cmake_minimum_required(VERSION 3.0.2)
project(runtime_manager)
find_package(catkin REQUIRED)
catkin_package()
catkin_install_python(PROGRAMS
  scripts/runtimeMain.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

**scripts/** altında `runtimeMain.py` bulunsun ve yürütülebilir olsun:

```bash
chmod +x scripts/runtimeMain.py
rosrun runtime_manager runtimeMain.py
```

---

### 5) Kullanım

Uygulama açıldığında üstte sekmeler bulunur: **Launch**, **control**, **Topics**, **Telemetri**.

#### 5.1 Launch

* Her satır bir launch grubunu temsil eder (`Revolt`, `Localization`, `drivers`, `planning`, `visualization`, `perception`, `joystick`, `stm32`).
* **ref**: İlgili launch dosyasını dosya seçiciden manuel gösterebilirsin.
* **Buton (örn. “planning”)**: Butona basınca o satırda yazan launch çalışır. Varsayılan olarak `rospack find` ile ilgili paket içinde beklenen path otomatik doldurulur.
* Tüm launch’lar **ayrı bir xterm** penceresinde açılır; böylece logları görebilirsin ve bağımsız kapatabilirsin.

#### 5.2 control

Her alt bölümde ilgili düğümler için **checkbox**’lar ve **params** butonları vardır:

* **Perception**: `filters.launch`, `services_client.launch`, `wayarea2grid_lanelet2.launch`, `lidar_euclidean_cluster_detect.launch`, `tracker_with_cloud.launch`.
* **Planning**: `pure_pursuit.launch`, `route_planner_ll2_wayp.launch`, `bt_full_deneme.launch`, `light_status` (node), `velocity_fusion.launch`, `velocity_planner_wayp.launch`, `lexi_local_planner.launch`.
* **Revolt**: `localization.launch`, `perception.launch`, `visualization.launch`, `tf.launch`.
* **Localization**: `hdl_global_localization.launch`.
* **Drivers**: `xsens_driver.launch`, `tis_camera.launch`, `VLP16_points.launch`.

Bir **checkbox** işaretlendiğinde ilgili launch ayrı bir **xterm**’de başlatılır; kaldırıldığında proses sonlandırılır. `rviz` ve `roscore` için ayrıca butonlar mevcuttur.

#### 5.3 Topics

* **View Topic**: Sistemdeki tüm topic’leri listele.
* **Start**: Sağdaki metin kutusuna yazdığın bir topic adını `rostopic echo` ile dinlemeye başlar ve alttaki panele akıtır.

#### 5.4 Telemetri

* Klavye görselleri (W/A/S/D) ve (isteğe bağlı) CPU/GPU barları yer alır. Bu bölüm, sürümüne göre “devam eden çalışma” niteliğinde olabilir.

---

### 6) Parametre Düzenleme (Launch/Param)

Arayüzdeki **params** butonları, ilgili launch dosyasını okuyup parametre/arg değerlerini bir formda gösterir. Düzenleyip **Save** dediğinde değerler **doğrudan launch dosyasına yazılır**.

* `arg default` düzenleme
* `arg value` düzenleme
* `param value` düzenleme

> Değişiklikler versiyon kontrolünde takip edilsin diye launch dosyalarını repoda tutman önerilir.

---

### 7) Yapı ve Önemli Dosyalar

```
runtimeManager/
├─ runtimeMain.py        # Uygulamanın ana Qt penceresi ve iş mantığı
├─ runtimeUi.py          # PyQt Designer’dan üretilmiş arayüz kodu
├─ runtimeManagerUi.ui   # (isteğe bağlı) Qt Designer UI dosyası
├─ checkbox*.py          # Deneysel/küçük örnekler
├─ gpu.py, gpu_cpu_ram.py# Opsiyonel sistem göstergeleri
├─ param_editor.py       # Param düzenleme örneği/alt bileşen
├─ rospack.py            # Paket yolu bulma yardımcı betiği
└─ img/aisetLogo*.png    # (opsiyonel) pencere ikonları
```

> **İkonlar**: `runtimeMain.py` içinde pencere ikonları örnek bir dizine referans eder. Kendi ikonlarını `img/` altına koyup path’i güncelleyebilirsin veya ilgili satırları yorumlayabilirsin.

---

### 8) İyi Uygulamalar & Güvenlik Notları

* **Seri port izinleri**: Bazı butonlar (örn. `stm32`) çalıştırmadan önce `/dev/ttyUSB*` için izin yükseltir (`chmod 777`). Geliştirme dışında bu yöntem önerilmez. **Udev kuralı** tanımlayarak kalıcı ve güvenli izin ver:

  ```bash
  # /etc/udev/rules.d/99-serial.rules
  KERNEL=="ttyUSB[0-9]*", MODE="0666"
  # ardından
  sudo udevadm control --reload-rules && sudo udevadm trigger
  ```
* **ROS ortamı**: Uygulamayı çalıştırmadan önce mutlaka doğru workspace’i `source` et.
* **xterm/gnome-terminal**: Sisteminde mevcut değilse APT ile kur; Wayland/SSH üzerinde GUI çalıştırırken DISPLAY değişkenini kontrol et.

---

### 9) Sık Karşılaşılan Hatalar

| Problem                               | Neden                                          | Çözüm                                                          |
| ------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------- |
| `rospack find <pkg>` paket bulunamadı | Paket workspace’te yok ya da `source` edilmedi | Paketi kur/derle, `source devel/setup.bash`                    |
| `xterm: not found`                    | xterm kurulu değil                             | `sudo apt install xterm`                                       |
| RViz/roscore butonları çalışmıyor     | `gnome-terminal` yok                           | `sudo apt install gnome-terminal`                              |
| Launch dosyası yazılamıyor            | Dosya izni yok                                 | Dosya izinlerini kontrol et, gerekirse proje dizininde düzenle |
| Telemetri barları 0                   | `psutil/GPUtil` eksik                          | `pip3 install psutil GPUtil`                                   |

---

### 10) Geliştirme

* UI’yi güncellemek için `.ui` dosyasını Qt Designer ile aç, değiştir ve sonra:

  ```bash
  pyuic5 -x runtimeManagerUi.ui -o runtimeUi.py
  ```
* Katkı PR’ları: Kod stili (PEP8), tek iş yapılı fonksiyonlar, yorum satırları.

### 11) Lisans

TBD (projeye uygun lisansı ekleyin – ör. MIT).

---

## 🇬🇧 English

### 1) Overview

**Runtime Manager** is a lightweight PyQt5 desktop app that lets you start/stop frequently used ROS (Noetic) nodes/launches from a single GUI, tweak their parameters, and perform quick diagnostics.

* **Launch hub**: Ready buttons for `revolt`, `localization`, `planning`, `drivers`, `perception`, `visualization`, `joystick`, `stm32`.
* **Control panel**:

  * **Perception**: `lidar_detection` (filters, services\_client), `object_map` (wayarea2grid\_lanelet2), `lidar_euclidean_cluster_detect`, `ultralytics_ros` (tracker\_with\_cloud).
  * **Planning**: `pure_pursuit`, `route_planner_ll2`, `bt_behaviour_planner`, `ultralytics_ros` (light\_status), `velocity_calculator` (velocity\_fusion), `velocity_planner` (wayp), `lexi_local_planner`.
  * **Revolt**: `localization`, `perception`, `visualization`, `tf`.
  * **Localization**: `hdl_global_localization`.
  * **Drivers**: `xsens_driver`, `tis_camera_driver`, `velodyne_pointcloud (VLP16_points)`.
* **Parameter editing**: Update `arg/param` values directly from the GUI and write back to the launch file.
* **Topic viewer**: List all topics; echo a selected one.
* **Extras**: RViz/roscore shortcuts; optional CPU/GPU bars.

> Requires the related ROS packages to be present in your catkin workspace and a sourced environment.

---

### 2) Quick Start

```bash
# ROS Noetic – Ubuntu 20.04
cd ~/tetra_ws/src/external
git clone https://github.com/iamtaylan/runtime-manager.git runtimeManager

sudo apt update
sudo apt install -y python3-pyqt5 xterm gnome-terminal

cd ~/tetra_ws && catkin_make && source devel/setup.bash

cd src/external/runtimeManager
python3 runtimeMain.py
```

---

### 3) Requirements

* **OS**: Ubuntu 20.04 (ROS Noetic)
* **ROS packages** available in your workspace (see the list above)
* **App deps**: `python3-pyqt5`, `xterm`, `gnome-terminal`, optional `psutil`/`GPUtil`

---

### 4) Alternative Setups

* **venv** with `pip install pyqt5 psutil GPUtil`
* **ROS package** integration with minimal `package.xml`/`CMakeLists.txt` and `rosrun runtime_manager runtimeMain.py`

---

### 5) Usage

* **Launch tab**: choose or auto-detected launch paths (via `rospack`) and start them in dedicated **xterm** windows.
* **control tab**: checkboxes to start/stop groups (Perception, Planning, Revolt, Localization, Drivers) and **params** buttons to edit launch/param values.
* **Topics tab**: list topics and `rostopic echo` a selected one.
* **Telemetri**: W/A/S/D visuals and optional CPU/GPU bars.

---

### 6) Parameter Editing

* Edit `arg default`, `arg value`, or `param value` via dedicated editors; changes are written back to the launch file.

---

### 7) Structure

```
runtimeManager/
  runtimeMain.py
  runtimeUi.py
  runtimeManagerUi.ui
  checkbox*.py
  gpu.py, gpu_cpu_ram.py
  param_editor.py
  rospack.py
  img/
```

> Update/remove window icon paths in `runtimeMain.py` if you don’t keep `img/` the same.

---

### 8) Security & Best Practices

* Prefer **udev rules** over `chmod 777` for `/dev/ttyUSB*` access (see example above).
* Always `source` the right catkin workspace before starting the app.
* Ensure `xterm`/`gnome-terminal` is installed; check your DISPLAY on SSH/Wayland sessions.

---

### 9) Troubleshooting

| Problem                         | Cause                         | Fix                               |
| ------------------------------- | ----------------------------- | --------------------------------- |
| `rospack find <pkg>` not found  | Package missing / not sourced | Build & `source devel/setup.bash` |
| `xterm: not found`              | xterm not installed           | `sudo apt install xterm`          |
| RViz/roscore buttons do nothing | `gnome-terminal` missing      | `sudo apt install gnome-terminal` |
| Cannot write launch file        | Permission issue              | Fix file perms / edit within repo |
| Telemetry bars stuck at 0       | `psutil/GPUtil` missing       | `pip3 install psutil GPUtil`      |

---

### 10) Development

* Update UI with:

```bash
pyuic5 -x runtimeManagerUi.ui -o runtimeUi.py
```

### 11) License

TBD (e.g., MIT).
