import subprocess
import re

def get_cpu_core_temperatures():
    # 'sensors' komutunu çalıştır
    result = subprocess.run(['sensors'], capture_output=True, text=True)
    output = result.stdout

    # CPU çekirdeklerinin sıcaklıklarını almak için düzenli ifadeyi kullan
    core_temp_pattern = re.compile(r'^Core\s+\d+:\s+\+(\d+)\.(\d+)°C', re.MULTILINE)
    core_temperatures = core_temp_pattern.findall(output)

    # Sıcaklıkları derecelerde birleştir
    temperatures = [f"{int(t[0])}.{t[1]}°C" for t in core_temperatures]
    
    return temperatures

core_temperatures = get_cpu_core_temperatures()
print("CPU Çekirdek Sıcaklıkları:")
for i, temp in enumerate(core_temperatures):
    print(f"Core {i}: {temp}")
