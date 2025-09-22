import subprocess

def get_file_path(package_name, file_name):
    try:
        # rospack komutunu kullanarak paketin yolunu bul
        package_path = subprocess.check_output(['rospack', 'find', package_name], text=True).strip()
        if not package_path:
            raise ValueError("Paket bulunamadı.")
        
        # Dosya yolunu oluştur
        file_path = f"{package_path}/{file_name}"
        return file_path

    except subprocess.CalledProcessError as e:
        print(f"Komut çalıştırılırken hata oluştu: {e}")
    except ValueError as e:
        print(e)

# Kullanım örneği
package_name = 'revolt'
file_name = 'launch/revolt.launch'
full_path = get_file_path(package_name, file_name)
print(f"Tam yol: {full_path}")
