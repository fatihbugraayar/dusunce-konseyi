"""
Düşünce Konseyi - Konsey Yöneticisi
Bu modül, konsey üyelerini yöneten ve beyin fırtınasını koordine eden sınıfı içerir.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Optional
from konsey_uyesi import KonseyUyesi, VarsayilanKonseyUyeleri
from llm_asistan import LLMAsistan


class KonseyYoneticisi:
    """
    Konsey üyelerini yönetir ve beyin fırtınası sürecini koordine eder.
    
    Attributes:
        uyeler (List[KonseyUyesi]): Konsey üyeleri listesi
        llm_asistan (LLMAsistan): LLM ile iletişim asistanı
        kayit_dizini (Path): Konsey sonuçlarının kaydedileceği dizin
    """
    
    def __init__(self, llm_asistan: LLMAsistan, kayit_dizini: str = "konsey_kayitlari"):
        """
        Konsey yöneticisini başlatır.
        
        Args:
            llm_asistan: LLM asistan nesnesi
            kayit_dizini: Sonuçların kaydedileceği dizin
        """
        self.llm_asistan = llm_asistan
        self.kayit_dizini = Path(kayit_dizini)
        self.kayit_dizini.mkdir(exist_ok=True)
        
        self.uyeler: List[KonseyUyesi] = []
        self._konsey_dosyasi = Path("konsey_uyeler.json")
        
        # Konsey üyelerini yükle veya varsayılanları kullan
        self._uyeleri_yukle()
    
    def _uyeleri_yukle(self):
        """Konsey üyelerini dosyadan yükler veya varsayılanları oluşturur."""
        if self._konsey_dosyasi.exists():
            try:
                with open(self._konsey_dosyasi, 'r', encoding='utf-8') as f:
                    veri = json.load(f)
                    self.uyeler = [KonseyUyesi.sozlukten_olustur(uye_veri) 
                                  for uye_veri in veri]
                print(f"✓ {len(self.uyeler)} konsey üyesi yüklendi.")
            except Exception as e:
                print(f"⚠️  Konsey üyeleri yüklenemedi: {e}")
                print("Varsayılan üyeler oluşturuluyor...")
                self._varsayilan_uyeleri_olustur()
        else:
            self._varsayilan_uyeleri_olustur()
    
    def _varsayilan_uyeleri_olustur(self):
        """Varsayılan konsey üyelerini oluşturur ve kaydeder."""
        self.uyeler = VarsayilanKonseyUyeleri.tum_uyeleri_al()
        self._uyeleri_kaydet()
        print(f"✓ {len(self.uyeler)} varsayılan konsey üyesi oluşturuldu.")
    
    def _uyeleri_kaydet(self):
        """Konsey üyelerini dosyaya kaydeder."""
        try:
            with open(self._konsey_dosyasi, 'w', encoding='utf-8') as f:
                json.dump([uye.sozluge_cevir() for uye in self.uyeler], 
                         f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️  Konsey üyeleri kaydedilemedi: {e}")
    
    def aktif_uyeleri_al(self) -> List[KonseyUyesi]:
        """
        Sadece aktif konsey üyelerini döndürür.
        
        Returns:
            Aktif üyelerin listesi
        """
        return [uye for uye in self.uyeler if uye.aktif]
    
    def uye_ekle(self, uye: KonseyUyesi):
        """
        Yeni bir konsey üyesi ekler.
        
        Args:
            uye: Eklenecek konsey üyesi
        """
        self.uyeler.append(uye)
        self._uyeleri_kaydet()
        print(f"✓ {uye.ad} konseye eklendi.")
    
    def uye_duzenle(self, index: int, yeni_uye: KonseyUyesi):
        """
        Mevcut bir konsey üyesini düzenler.
        
        Args:
            index: Düzenlenecek üyenin indeksi
            yeni_uye: Yeni üye bilgileri
        """
        if 0 <= index < len(self.uyeler):
            self.uyeler[index] = yeni_uye
            self._uyeleri_kaydet()
            print(f"✓ Üye güncellendi.")
        else:
            print("❌ Geçersiz üye indeksi!")
    
    def uye_aktiflik_degistir(self, index: int):
        """
        Bir üyenin aktiflik durumunu değiştirir.
        
        Args:
            index: Üye indeksi
        """
        if 0 <= index < len(self.uyeler):
            self.uyeler[index].aktif = not self.uyeler[index].aktif
            durum = "aktif" if self.uyeler[index].aktif else "pasif"
            self._uyeleri_kaydet()
            print(f"✓ {self.uyeler[index].ad} artık {durum}.")
        else:
            print("❌ Geçersiz üye indeksi!")
    
    def beyin_firtinasi_yap(self, plan_metni: str, plan_basligi: str) -> Dict[str, str]:
        """
        Tüm aktif konsey üyelerinden görüş alarak beyin fırtınası yapar.
        
        Args:
            plan_metni: Değerlendirilecek plan
            plan_basligi: Plan başlığı
            
        Returns:
            Üye adı -> görüş eşlemesi içeren sözlük
        """
        aktif_uyeler = self.aktif_uyeleri_al()
        
        if not aktif_uyeler:
            print("⚠️  Aktif konsey üyesi yok!")
            return {}
        
        print(f"\n🧠 Konsey Beyin Fırtınası Başlıyor...")
        print(f"📊 {len(aktif_uyeler)} üyeden görüş alınacak")
        print("=" * 60)
        
        gorusler: Dict[str, str] = {}
        
        for i, uye in enumerate(aktif_uyeler, 1):
            print(f"\n[{i}/{len(aktif_uyeler)}] 💭 {uye.ad} düşünüyor...")
            
            try:
                # LLM'den görüş al
                prompt = uye.prompt_olustur(plan_metni)
                prompt += "\n\nÖNEMLİ: Cevabını maksimum 500 karakter ile sınırla. Kısa ve öz ol."
                
                # Provider'a göre API çağrısı yap
                if self.llm_asistan.provider == 'openrouter':
                    gorus = self.llm_asistan._openrouter_request(prompt)
                else:
                    gorus = self.llm_asistan._gemini_request(prompt)
                
                # 500 karakter sınırlaması uygula
                if len(gorus) > 500:
                    gorus = gorus[:500] + "..."
                
                gorusler[uye.ad] = gorus
                
                # Kısa önizleme göster
                onizleme = gorus[:150].replace('\n', ' ') + "..."
                print(f"   ✓ Görüş alındı: {onizleme}")
                
            except Exception as e:
                hata_mesaji = f"Görüş alınamadı: {str(e)}"
                gorusler[uye.ad] = hata_mesaji
                print(f"   ❌ {hata_mesaji}")
        
        print("\n" + "=" * 60)
        print("✅ Beyin fırtınası tamamlandı!\n")
        
        # Sonuçları kaydet
        self._beyin_firtinasi_kaydet(plan_basligi, plan_metni, gorusler)
        
        return gorusler
    
    def _beyin_firtinasi_kaydet(self, baslik: str, plan: str, gorusler: Dict[str, str]):
        """
        Beyin fırtınası sonuçlarını HTML, JSON ve TXT formatlarında kaydeder.
        
        Args:
            baslik: Plan başlığı
            plan: Plan metni
            gorusler: Üye görüşleri
        """
        from datetime import datetime
        import webbrowser
        
        # Güvenli dosya adı
        guvenli_ad = baslik[:50].replace(' ', '_').replace('/', '_')
        zaman_damgasi = datetime.now().strftime('%Y%m%d_%H%M%S')
        dosya_adi = f"{guvenli_ad}_{zaman_damgasi}"
        
        # HTML formatı (birincil çıktı)
        html_yolu = self.kayit_dizini / f"{dosya_adi}.html"
        html_icerigi = self._html_rapor_olustur(baslik, plan, gorusler)
        
        with open(html_yolu, 'w', encoding='utf-8') as f:
            f.write(html_icerigi)
        
        # JSON formatı
        json_yolu = self.kayit_dizini / f"{dosya_adi}.json"
        json_veri = {
            "baslik": baslik,
            "plan": plan,
            "tarih": datetime.now().isoformat(),
            "katilimci_sayisi": len(gorusler),
            "gorusler": [
                {
                    "uye": uye_ad,
                    "gorus": gorus
                }
                for uye_ad, gorus in gorusler.items()
            ]
        }
        
        with open(json_yolu, 'w', encoding='utf-8') as f:
            json.dump(json_veri, f, ensure_ascii=False, indent=2)
        
        # TXT formatı (yedek)
        txt_yolu = self.kayit_dizini / f"{dosya_adi}.txt"
        with open(txt_yolu, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("🧠 DÜŞÜNCE KONSEYİ - BEYİN FIRTINASI RAPORU\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"📝 Plan: {baslik}\n")
            f.write(f"📅 Tarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
            f.write(f"👥 Katılımcı Sayısı: {len(gorusler)}\n\n")
            f.write("=" * 70 + "\n")
            f.write("PLAN İÇERİĞİ\n")
            f.write("=" * 70 + "\n")
            f.write(plan + "\n\n")
            
            for i, (uye_ad, gorus) in enumerate(gorusler.items(), 1):
                f.write("=" * 70 + "\n")
                f.write(f"{i}. {uye_ad.upper()}\n")
                f.write("=" * 70 + "\n")
                f.write(gorus + "\n\n")
        
        print(f"💾 Sonuçlar kaydedildi:")
        print(f"   🌐 HTML: {html_yolu}")
        print(f"   📋 JSON: {json_yolu}")
        print(f"   📄 TXT:  {txt_yolu}")
        
        # HTML dosyasını tarayıcıda otomatik aç
        try:
            webbrowser.open(f'file://{html_yolu.absolute()}')
            print(f"\n✅ Rapor tarayıcıda açılıyor...")
        except Exception as e:
            print(f"⚠️  Rapor tarayıcıda açılamadı: {e}")
    
    def _html_rapor_olustur(self, baslik: str, plan: str, gorusler: Dict[str, str]) -> str:
        """
        Konsey raporunu HTML formatında oluşturur.
        
        Args:
            baslik: Plan başlığı
            plan: Plan metni
            gorusler: Üye görüşleri
            
        Returns:
            HTML metin
        """
        from datetime import datetime
        
        # Konsey üyelerinin renkli tasarımı
        renk_map = {
            "Baş Asistan": "#4A90E2",
            "Finansalcı": "#7ED321",
            "Avukat": "#F5A623",
            "Halk": "#50E3C2",
            "Zengin": "#9013FE",
            "Memur": "#B8E986",
            "Reklamcı": "#FF6B6B"
        }
        
        html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Düşünce Konseyi - {baslik}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: #333;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        
        header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .meta {{
            display: flex;
            justify-content: center;
            gap: 30px;
            font-size: 0.95em;
            margin-top: 20px;
            flex-wrap: wrap;
        }}
        
        .meta-item {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .plan-section {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 30px;
            border-left: 5px solid #667eea;
        }}
        
        .plan-section h2 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}
        
        .plan-section p {{
            line-height: 1.6;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        
        .gorusler {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }}
        
        .gorus-kart {{
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .gorus-kart:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }}
        
        .gorus-header {{
            padding: 15px 20px;
            color: white;
            font-weight: bold;
            font-size: 1.1em;
        }}
        
        .gorus-icerik {{
            padding: 20px;
            background: white;
            line-height: 1.7;
            font-size: 0.95em;
            max-height: 400px;
            overflow-y: auto;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
        
        .gorus-icerik::-webkit-scrollbar {{
            width: 6px;
        }}
        
        .gorus-icerik::-webkit-scrollbar-track {{
            background: #f1f1f1;
        }}
        
        .gorus-icerik::-webkit-scrollbar-thumb {{
            background: #888;
            border-radius: 3px;
        }}
        
        footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 0.9em;
            border-top: 1px solid #ddd;
        }}
        
        .baslik {{
            color: #667eea;
            font-size: 1.4em;
            margin-bottom: 20px;
            text-align: center;
        }}
        
        @media (max-width: 768px) {{
            header h1 {{
                font-size: 1.8em;
            }}
            
            .gorusler {{
                grid-template-columns: 1fr;
            }}
            
            .meta {{
                flex-direction: column;
                gap: 10px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🧠 DÜŞÜNCE KONSEYİ</h1>
            <p>Çoklu Perspektif Beyin Fırtınası Raporu</p>
            <div class="meta">
                <div class="meta-item">
                    <span>📝</span>
                    <strong>{baslik}</strong>
                </div>
                <div class="meta-item">
                    <span>📅</span>
                    <strong>{datetime.now().strftime('%d.%m.%Y %H:%M')}</strong>
                </div>
                <div class="meta-item">
                    <span>👥</span>
                    <strong>{len(gorusler)} Uzman Görüşü</strong>
                </div>
            </div>
        </header>
        
        <div class="content">
            <div class="plan-section">
                <h2>📋 Plan / Fikir İçeriği</h2>
                <p>{self._html_escape(plan)}</p>
            </div>
            
            <h2 class="baslik">💭 Konsey Görüşleri</h2>
            
            <div class="gorusler">
"""
        
        # Her konsey üyesinin görüşünü ekle
        for uye_ad, gorus in gorusler.items():
            renk = renk_map.get(uye_ad, "#667eea")
            html += f"""                <div class="gorus-kart">
                    <div class="gorus-header" style="background-color: {renk};">
                        {uye_ad}
                    </div>
                    <div class="gorus-icerik">
                        {self._html_escape(gorus)}
                    </div>
                </div>
"""
        
        html += """            </div>
        </div>
        
        <footer>
            <p>Düşünce Konseyi v2.0 - LLM destekli beyin fırtınası platformu</p>
            <p>Her bir görüş farklı bir perspektiften sunulan tarafsız değerlendirmedir.</p>
        </footer>
    </div>
</body>
</html>
"""
        return html
    
    @staticmethod
    def _html_escape(text: str) -> str:
        """
        HTML karakterlerini escape eder.
        
        Args:
            text: Escape edilecek metin
            
        Returns:
            Escape edilmiş metin
        """
        return (text
                .replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;')
                .replace("'", '&#39;'))
