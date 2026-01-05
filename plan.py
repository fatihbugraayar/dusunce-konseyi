"""
Düşünce Konseyi - Plan Sınıfı
Bu modül, kullanıcının girdiği planları temsil eden Plan sınıfını içerir.
"""

import json
from datetime import datetime
from typing import Dict, Optional


class Plan:
    """
    Kullanıcının beyin fırtınası planını temsil eden sınıf.
    
    Attributes:
        baslik (str): Planın başlığı
        icerik (str): Planın ham içeriği (kullanıcı girişi)
        duzenli_icerik (str): LLM tarafından düzenlenmiş içerik
        olusturma_zamani (datetime): Planın oluşturulma zamanı
    """
    
    def __init__(self, baslik: str, icerik: str):
        """
        Plan nesnesini başlatır.
        
        Args:
            baslik: Planın başlığı
            icerik: Planın içeriği
        """
        self.baslik = baslik
        self.icerik = icerik
        self.duzenli_icerik: Optional[str] = None
        self.olusturma_zamani = datetime.now()
    
    def duzenli_icerigi_ayarla(self, duzenli_icerik: str):
        """
        LLM tarafından düzenlenmiş içeriği ayarlar.
        
        Args:
            duzenli_icerik: Düzenlenmiş plan içeriği
        """
        self.duzenli_icerik = duzenli_icerik
    
    def turkce_metne_cevir(self) -> str:
        """
        Planı okunabilir Türkçe metin formatına çevirir.
        
        Returns:
            Türkçe formatlı plan metni
        """
        metin = f"=" * 50 + "\n"
        metin += f"PLAN: {self.baslik}\n"
        metin += f"Oluşturulma: {self.olusturma_zamani.strftime('%d.%m.%Y %H:%M')}\n"
        metin += f"=" * 50 + "\n\n"
        metin += "HAM İÇERİK:\n"
        metin += "-" * 50 + "\n"
        metin += f"{self.icerik}\n\n"
        
        if self.duzenli_icerik:
            metin += "DÜZENLENMİŞ İÇERİK:\n"
            metin += "-" * 50 + "\n"
            metin += f"{self.duzenli_icerik}\n"
        
        return metin
    
    def json_cevir(self) -> Dict:
        """
        Planı JSON formatına uygun sözlüğe çevirir.
        
        Returns:
            Plan verilerini içeren sözlük
        """
        return {
            "baslik": self.baslik,
            "ham_icerik": self.icerik,
            "duzenli_icerik": self.duzenli_icerik,
            "olusturma_zamani": self.olusturma_zamani.isoformat(),
            "timestamp": int(self.olusturma_zamani.timestamp())
        }
    
    def __str__(self) -> str:
        """Plan nesnesinin string temsilini döndürür."""
        return f"Plan(baslik='{self.baslik}', olusturma={self.olusturma_zamani.strftime('%d.%m.%Y %H:%M')})"
