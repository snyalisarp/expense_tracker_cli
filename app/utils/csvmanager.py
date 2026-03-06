import csv
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

class CSVManager:
    def __init__(self, filename: str, fieldnames: list):
        self.file_path = Path(filename)
        self.fieldnames = fieldnames
        self._initialize_db()

    def _initialize_db(self):
        """Dosya yoksa başlık satırı ile oluşturur."""
        if not self.file_path.exists() or self.file_path.stat().st_size == 0:
            with open(self.file_path, mode='w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=self.fieldnames)
                writer.writeheader()

    def get_all(self) -> list[dict]:
        """Tüm kayıtları okur. (Okuma işlemi mecburen tüm dosyayı tarar)"""
        try:
            with open(self.file_path, mode='r', encoding='utf-8', newline='') as f:
                return list(csv.DictReader(f))
        except FileNotFoundError:
            return []

    def add(self, data_dict: dict) -> bool:
        """
        EN İYİ PRATİK: Dosyanın tamamını okumadan sadece sona ekler.
        """
        try:
            with open(self.file_path, mode='a', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=self.fieldnames)
                writer.writerow(data_dict)
            return True
        except Exception as e:
            print(f"Ekleme hatası: {e}")
            return False

    def save(self, item_dict: dict) -> bool:
        """
        Güncelleme veya Ekleme: Mevcutsa günceller, yoksa ekler.
        Akış (Stream) yöntemini kullanarak belleği yormaz.
        """
        item_id = str(item_dict['id'])
        found = False
        
        # Geçici dosya oluşturulur
        temp_file = NamedTemporaryFile(mode='w', delete=False, encoding='utf-8', newline='')
        try:
            with open(self.file_path, mode='r', encoding='utf-8', newline='') as r_file, temp_file:
                reader = csv.DictReader(r_file)
                writer = csv.DictWriter(temp_file, fieldnames=self.fieldnames)
                writer.writeheader()
                
                for row in reader:
                    if str(row['id']) == item_id:
                        writer.writerow(item_dict) # Güncelle
                        found = True
                    else:
                        writer.writerow(row) # Aynen aktar
                
                if not found:
                    writer.writerow(item_dict) # Yeni kayıt olarak ekle
            
            # Eski dosyanın üzerine geçici dosyayı yaz
            os.replace(temp_file.name, self.file_path)
            return True
        except Exception as e:
            if os.path.exists(temp_file.name):
                os.remove(temp_file.name)
            print(f"Kaydetme hatası: {e}")
            return False

    def delete(self, search_key: str, search_value) -> bool:
        """
        EN İYİ PRATİK: Satır satır okuyup eşleşmeyenleri yeni dosyaya yazar.
        """
        target_value = str(search_value)
        deleted = False
        temp_file = NamedTemporaryFile(mode='w', delete=False, encoding='utf-8', newline='')
        
        try:
            with open(self.file_path, mode='r', encoding='utf-8', newline='') as r_file, temp_file:
                reader = csv.DictReader(r_file)
                writer = csv.DictWriter(temp_file, fieldnames=self.fieldnames)
                writer.writeheader()
                
                for row in reader:
                    if str(row.get(search_key)) == target_value:
                        deleted = True
                        continue # Bu satırı yazma (silmiş ol)
                    writer.writerow(row)
            
            os.replace(temp_file.name, self.file_path)
            return deleted
        except Exception as e:
            if os.path.exists(temp_file.name):
                os.remove(temp_file.name)
            print(f"Silme hatası: {e}")
            return False

    def get_next_id(self) -> int:
        """En yüksek ID'yi bulmak için dosyayı sondan okumak daha verimlidir."""
        data = self.get_all()
        if not data: return 1
        return max([int(item['id']) for item in data], default=0) + 1