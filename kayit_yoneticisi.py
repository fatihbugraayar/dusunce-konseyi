"""
Düşünce Konseyi - Kayıt Yöneticisi
Bu modül, planların dosyaya kaydedilmesini yöneten sınıfı içerir.
"""

import json
import os
from pathlib import Path
from typing import Optional
from plan import Plan


class KayitYoneticisi:
    """
    Planların dosya sistemine kaydedilmesini yöneten sınıf.
    
    Attributes:
        kayit_dizini (Path): Planların kaydedileceği dizin
    """
    
    def __init__(self, kayit_dizini: str = "plans"):
        """
        Kayıt yöneticisini başlatır.
        
        Args:
            kayit_dizini: Planların kaydedileceği dizin adı
        """
        self.kayit_dizini = Path(kayit_dizini)
        self._dizin_olustur()
    
    def _dizin_olustur(self):
        """Kayıt dizini yoksa oluşturur."""
        self.kayit_dizini.mkdir(exist_ok=True)
    
    def _guvenli_dosya_adi_olustur(self, baslik: str) -> str:
        """
        Başlıktan güvenli bir dosya adı oluşturur.
        
        Args:
            baslik: Plan başlığı
            
        Returns:
            Güvenli dosya adı
        """
        # Türkçe karakterleri değiştir
        duzenleme_tablosu = str.maketrans({
            'ı': 'i', 'ğ': 'g', 'ü': 'u', 'ş': 's', 'ö': 'o', 'ç': 'c',
            'İ': 'I', 'Ğ': 'G', 'Ü': 'U', 'Ş': 'S', 'Ö': 'O', 'Ç': 'C',
            ' ': '_', '/': '_', '\\': '_', ':': '_', '*': '_',
            '?': '_', '"': '_', '<': '_', '>': '_', '|': '_'
        })
        
        guvenli_ad = baslik.translate(duzenleme_tablosu)
        guvenli_ad = guvenli_ad[:50]  # Maksimum 50 karakter
        
        return guvenli_ad.lower()
    
    def turkce_kaydet(self, plan: Plan) -> str:
        """
        Planı Türkçe metin formatında kaydeder.
        
        Args:
            plan: Kaydedilecek Plan nesnesi
            
        Returns:
            Oluşturulan dosyanın yolu
        """
        dosya_adi = self._guvenli_dosya_adi_olustur(plan.baslik)
        dosya_yolu = self.kayit_dizini / f"{dosya_adi}.txt"
        
        # Aynı isimde dosya varsa, sonuna numara ekle
        sayac = 1
        while dosya_yolu.exists():
            dosya_yolu = self.kayit_dizini / f"{dosya_adi}_{sayac}.txt"
            sayac += 1
        
        with open(dosya_yolu, 'w', encoding='utf-8') as f:
            f.write(plan.turkce_metne_cevir())
        
        return str(dosya_yolu)
    
    def json_kaydet(self, plan: Plan) -> str:
        """
        Planı JSON formatında kaydeder.
        
        Args:
            plan: Kaydedilecek Plan nesnesi
            
        Returns:
            Oluşturulan dosyanın yolu
        """
        dosya_adi = self._guvenli_dosya_adi_olustur(plan.baslik)
        dosya_yolu = self.kayit_dizini / f"{dosya_adi}.json"
        
        # Aynı isimde dosya varsa, sonuna numara ekle
        sayac = 1
        while dosya_yolu.exists():
            dosya_yolu = self.kayit_dizini / f"{dosya_adi}_{sayac}.json"
            sayac += 1
        
        with open(dosya_yolu, 'w', encoding='utf-8') as f:
            json.dump(plan.json_cevir(), f, ensure_ascii=False, indent=2)
        
        return str(dosya_yolu)
    
    def kaydet(self, plan: Plan) -> tuple[str, str]:
        """
        Planı hem Türkçe hem JSON formatında kaydeder.
        
        Args:
            plan: Kaydedilecek Plan nesnesi
            
        Returns:
            (turkce_dosya_yolu, json_dosya_yolu) tuple'ı
        """
        turkce_yol = self.turkce_kaydet(plan)
        json_yol = self.json_kaydet(plan)
        
        return turkce_yol, json_yol
