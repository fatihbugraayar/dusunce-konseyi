"""
Düşünce Konseyi - LLM Asistan
Bu modül, Gemini API ile iletişimi yöneten sınıfı içerir.
"""

import os
from typing import Optional
import google.generativeai as genai
from dotenv import load_dotenv


class LLMAsistan:
    """
    Gemini API ile iletişimi yöneten asistan sınıfı.
    
    Attributes:
        model: Gemini generative model
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        LLM asistanını başlatır.
        
        Args:
            api_key: Gemini API anahtarı (None ise .env'den yüklenir)
        """
        # .env dosyasından API anahtarını yükle
        load_dotenv()
        
        if api_key is None:
            api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY bulunamadı! "
                "Lütfen .env dosyasında tanımlayın veya parametre olarak verin."
            )
        
        # Gemini API'yi yapılandır
        genai.configure(api_key=api_key)
        
        # Modeli başlat - Gemma 3
        self.model = genai.GenerativeModel('gemma-3')
    
    def plani_duzenle(self, ham_plan: str) -> str:
        """
        Ham planı düzenleyip yapılandırılmış hale getirir.
        
        Args:
            ham_plan: Kullanıcının girdiği ham plan metni
            
        Returns:
            Düzenlenmiş ve yapılandırılmış plan
        """
        prompt = f"""
Sen bir beyin fırtınası asistanısın. Kullanıcının yazdığı planı/fikri analiz edip, 
düzenli ve yapılandırılmış bir formata çevir.

Kullanıcının Planı:
{ham_plan}

Lütfen bu planı şu formatta düzenle:
1. Ana Hedef: (Planın genel amacı)
2. Alt Hedefler: (Numaralandırılmış liste)
3. Gerekli Kaynaklar: (İhtiyaç duyulabilecek kaynaklar)
4. Olası Zorluklar: (Karşılaşılabilecek engeller)
5. Başarı Kriterleri: (Başarıyı ölçme yöntemleri)
6. Öneriler: (Ek öneriler ve geliştirmeler)

Cevabını Türkçe ve detaylı ver. Sadece düzenlenmiş planı yaz, başka açıklama ekleme.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Plan düzenlenirken hata oluştu: {str(e)}"
    
    def ozet_onerisi_al(self, baslik: str, icerik: str) -> str:
        """
        Plan için bir başlık önerisi alır (gelecekte kullanılabilir).
        
        Args:
            baslik: Mevcut başlık
            icerik: Plan içeriği
            
        Returns:
            Önerilen başlık
        """
        prompt = f"""
Aşağıdaki plan için kısa, öz ve açıklayıcı bir başlık öner.
Sadece başlığı yaz, başka bir şey yazma.

Plan İçeriği:
{icerik[:500]}...

Mevcut Başlık: {baslik}
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return baslik  # Hata durumunda mevcut başlığı döndür
