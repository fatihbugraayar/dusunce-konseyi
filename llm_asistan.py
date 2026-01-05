"""
Düşünce Konseyi - LLM Asistan
Bu modül, Gemini API ile iletişimi yöneten sınıfı içerir.
"""

import os
from typing import Optional
import google.generativeai as genai
from dotenv import load_dotenv
import requests


class LLMAsistan:
    """
    LLM API ile iletişimi yöneten asistan sınıfı.
    OpenRouter ve Gemini API desteği.
    
    Attributes:
        model: Generative model veya model adı
        provider: 'gemini' veya 'openrouter'
        api_key: API anahtarı
        model_name: Model adı
    """
    
    def __init__(self, api_key: Optional[str] = None, model_name: Optional[str] = None):
        """
        LLM asistanını başlatır.
        
        Args:
            api_key: API anahtarı (None ise .env'den yüklenir)
            model_name: Kullanılacak model adı
        """
        # .env dosyasından API anahtarlarını yükle
        load_dotenv()
        
        # Model adını belirle
        if model_name is None:
            from ayarlar_yoneticisi import AyarlarYoneticisi
            ayarlar = AyarlarYoneticisi()
            model_name = ayarlar.ayar_goster('model') or 'gemini-flash-latest'
        
        self.model_name = model_name
        
        # Provider'ı belirle (openrouter modelleri / ile başlar)
        if model_name.startswith('openrouter/'):
            self.provider = 'openrouter'
            self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
            if not self.api_key:
                raise ValueError(
                    "OPENROUTER_API_KEY bulunamadı! "
                    "Lütfen .env dosyasında tanımlayın."
                )
            # OpenRouter model adını temizle
            self.model_name = model_name.replace('openrouter/', '')
            self.model = None
        else:
            self.provider = 'gemini'
            self.api_key = api_key or os.getenv('GEMINI_API_KEY')
            if not self.api_key:
                raise ValueError(
                    "GEMINI_API_KEY bulunamadı! "
                    "Lütfen .env dosyasında tanımlayın veya parametre olarak verin."
                )
            # Gemini API'yi yapılandır
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(model_name)
    
    def _openrouter_request(self, prompt: str) -> str:
        """
        OpenRouter API'ye istek gönderir.
        
        Args:
            prompt: Gönderilecek prompt
            
        Returns:
            Model yanıtı
        """
        try:
            print(f"   [OpenRouter] API cagrisi yapiliyor ({self.model_name})...")
            print(f"   [OpenRouter] Prompt uzunlugu: {len(prompt)} karakter")
            
            response = requests.post(
                url="https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost",
                    "X-Title": "Dusunce Konseyi"
                },
                json={
                    "model": self.model_name,
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": 1000
                },
                timeout=45
            )
            
            print(f"   [OpenRouter] Status Code: {response.status_code}")
            response.raise_for_status()
            
            result = response.json()
            if "choices" in result and len(result["choices"]) > 0:
                content = result["choices"][0]["message"]["content"]
                print(f"   [OpenRouter] Yanit alindi: {len(content)} karakter")
                return content
            else:
                error_msg = f"OpenRouter yanit hatasi: Beklenmeyen format - {result}"
                print(f"   [HATA] {error_msg}")
                return error_msg
        except requests.exceptions.Timeout:
            error_msg = "OpenRouter API zaman asimi! (45 saniye). Lutfen tekrar deneyin veya baska model secin."
            print(f"   [TIMEOUT] {error_msg}")
            return error_msg
        except requests.exceptions.RequestException as e:
            error_msg = f"OpenRouter baglanti hatasi: {str(e)}"
            print(f"   [HATA] {error_msg}")
            return error_msg
        except Exception as e:
            error_msg = f"OpenRouter API hatasi: {str(e)}"
            print(f"   [HATA] {error_msg}")
            return error_msg
    
    def _gemini_request(self, prompt: str) -> str:
        """
        Gemini API'ye istek gönderir.
        
        Args:
            prompt: Gönderilecek prompt
            
        Returns:
            Model yanıtı
        """
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            error_msg = str(e)
            if "404" in error_msg:
                return f"Gemini API hatası: Model bulunamadı. Lütfen Ayarlar > Model Değiştir menüsünden güncel bir model seçin. Hata: {error_msg}"
            return f"Gemini API hatası: {error_msg}"
    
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

ÇOK ÖNEMLİ TÜRKÇE KURALLARI:
- SADECE Türkçe yaz, başka dil kullanma
- Türkçe karakter kullan: ç, ğ, ı, ö, ş, ü
- Düzgün ve anlaşılır cümleler kur
- Anlamsız veya bozuk cümleler yazma
- Profesyonel ve akıcı Türkçe kullan

Cevabını Türkçe ve detaylı ver. Sadece düzenlenmiş planı yaz, başka açıklama ekleme.
"""
        
        try:
            if self.provider == 'openrouter':
                return self._openrouter_request(prompt)
            else:
                return self._gemini_request(prompt)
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
            if self.provider == 'openrouter':
                return self._openrouter_request(prompt).strip()
            else:
                return self._gemini_request(prompt).strip()
        except Exception as e:
            return baslik  # Hata durumunda mevcut başlığı döndür
