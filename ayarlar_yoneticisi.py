"""
Düşünce Konseyi - Ayarlar Yöneticisi
Bu modül, uygulama ayarlarını yöneten sınıfı içerir.
"""

import json
import os
from pathlib import Path
from typing import Optional


class AyarlarYoneticisi:
    """
    Uygulama ayarlarını yönetir (API anahtarı, tercihler vb.).
    
    Attributes:
        ayarlar_dosyasi (Path): Ayarların kaydedileceği dosya
        ayarlar (dict): Mevcut ayarlar
    """
    
    def __init__(self, ayarlar_dosyasi: str = "ayarlar.json"):
        """
        Ayarlar yöneticisini başlatır.
        
        Args:
            ayarlar_dosyasi: Ayarların kaydedileceği dosya adı
        """
        self.ayarlar_dosyasi = Path(ayarlar_dosyasi)
        self.ayarlar = self._yukle()
    
    def _yukle(self) -> dict:
        """
        Ayarları dosyadan yükler.
        
        Returns:
            Ayarlar sözlüğü
        """
        if self.ayarlar_dosyasi.exists():
            try:
                with open(self.ayarlar_dosyasi, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"⚠️  Ayarlar yüklenemedi: {e}")
                return self._varsayilan_ayarlar()
        else:
            return self._varsayilan_ayarlar()
    
    def _varsayilan_ayarlar(self) -> dict:
        """Varsayılan ayarları döndürür."""
        return {
            "api_key_kayitli": False,
            "otomatik_dosya_ac": True,
            "varsayilan_kayit_dizini": "plans",
            "varsayilan_konsey_dizini": "konsey_kayitlari",
            "model": "gemini-flash-latest"
        }
    
    def kaydet(self):
        """Ayarları dosyaya kaydeder."""
        try:
            with open(self.ayarlar_dosyasi, 'w', encoding='utf-8') as f:
                json.dump(self.ayarlar, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️  Ayarlar kaydedilemedi: {e}")
    
    def api_key_al(self) -> Optional[str]:
        """
        API anahtarını .env dosyasından alır.
        
        Returns:
            API anahtarı veya None
        """
        from dotenv import load_dotenv
        load_dotenv()
        return os.getenv('GEMINI_API_KEY')
    
    def api_key_ayarla(self, yeni_key: str) -> bool:
        """
        Yeni API anahtarını .env dosyasına kaydeder.
        
        Args:
            yeni_key: Yeni API anahtarı
            
        Returns:
            Başarılı ise True
        """
        try:
            # .env dosyasını oku
            env_dosyasi = Path('.env')
            
            if env_dosyasi.exists():
                with open(env_dosyasi, 'r', encoding='utf-8') as f:
                    satirlar = f.readlines()
                
                # GEMINI_API_KEY satırını bul ve güncelle
                bulundu = False
                for i, satir in enumerate(satirlar):
                    if satir.startswith('GEMINI_API_KEY='):
                        satirlar[i] = f'GEMINI_API_KEY={yeni_key}\n'
                        bulundu = True
                        break
                
                # Bulunamadıysa ekle
                if not bulundu:
                    satirlar.append(f'GEMINI_API_KEY={yeni_key}\n')
                
                # Dosyaya yaz
                with open(env_dosyasi, 'w', encoding='utf-8') as f:
                    f.writelines(satirlar)
            else:
                # .env dosyası yoksa oluştur
                with open(env_dosyasi, 'w', encoding='utf-8') as f:
                    f.write(f'GEMINI_API_KEY={yeni_key}\n')
            
            self.ayarlar['api_key_kayitli'] = True
            self.kaydet()
            return True
            
        except Exception as e:
            print(f"❌ API anahtarı kaydedilemedi: {e}")
            return False
    
    def ayar_goster(self, anahtar: str) -> any:
        """
        Belirli bir ayarı döndürür.
        
        Args:
            anahtar: Ayar anahtarı
            
        Returns:
            Ayar değeri
        """
        return self.ayarlar.get(anahtar)
    
    def ayar_degistir(self, anahtar: str, deger: any):
        """
        Bir ayarı değiştirir.
        
        Args:
            anahtar: Ayar anahtarı
            deger: Yeni değer
        """
        self.ayarlar[anahtar] = deger
        self.kaydet()
