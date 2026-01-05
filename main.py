"""
Düşünce Konseyi - Ana Program v2.0
LLM destekli beyin fırtınası ve fikir geliştirme platformu

Konsey sistemi ile çoklu perspektiften fikir analizi.
"""

import sys
import os
from pathlib import Path
from plan import Plan
from kayit_yoneticisi import KayitYoneticisi
from llm_asistan import LLMAsistan
from konsey_yoneticisi import KonseyYoneticisi
from konsey_uyesi import KonseyUyesi
from ayarlar_yoneticisi import AyarlarYoneticisi


class DusunceKonseyi:
    """
    Ana uygulama sınıfı - Konsol arayüzünü ve iş akışını yönetir.
    
    Attributes:
        kayit_yoneticisi: Dosya kayıt işlemlerini yöneten nesne
        llm_asistan: LLM ile iletişimi sağlayan nesne
        konsey_yoneticisi: Konsey üyelerini yöneten nesne
        ayarlar_yoneticisi: Uygulama ayarlarını yöneten nesne
    """
    
    def __init__(self):
        """Düşünce Konseyi uygulamasını başlatır."""
        self._baslik_goster()
        
        # Ayarları yükle
        self.ayarlar_yoneticisi = AyarlarYoneticisi()
        
        try:
            self.kayit_yoneticisi = KayitYoneticisi()
            
            # Seçili modeli al
            secili_model = self.ayarlar_yoneticisi.ayar_goster('model')
            print(f"🤖 Model: {secili_model}")
            
            self.llm_asistan = LLMAsistan(model_name=secili_model)
            self.konsey_yoneticisi = KonseyYoneticisi(self.llm_asistan)
            print("✓ Sistem başarıyla başlatıldı!")
            print()
        except ValueError as e:
            print(f"❌ Hata: {e}")
            print()
            print("Lütfen .env dosyası oluşturun ve GEMINI_API_KEY ekleyin.")
            print("Örnek: .env.example dosyasına bakabilirsiniz.")
            print()
            print("Ayarlar menüsünden API anahtarı ekleyebilirsiniz.")
            input("Devam etmek için Enter'a basın...")
            sys.exit(1)
    
    def _baslik_goster(self):
        """Uygulama başlığını gösterir."""
        print("\n" + "=" * 70)
        print("🧠 DÜŞÜNCE KONSEYİ - Çoklu Perspektif Beyin Fırtınası Platformu 🧠")
        print("=" * 70)
        print("v2.0 - Konsey Sistemi Aktif")
        print("=" * 70 + "\n")
    
    def _ekrani_temizle(self):
        """Konsol ekranını temizler."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def _onay_al(self, mesaj: str) -> bool:
        """
        Kullanıcıdan evet/hayır onayı alır.
        
        Args:
            mesaj: Gösterilecek onay mesajı
            
        Returns:
            True (evet) veya False (hayır)
        """
        while True:
            cevap = input(f"{mesaj} (E/H): ").strip().upper()
            if cevap in ['E', 'EVET', 'Y', 'YES']:
                return True
            elif cevap in ['H', 'HAYIR', 'N', 'NO']:
                return False
            print("⚠️  Lütfen 'E' (Evet) veya 'H' (Hayır) girin.")
    
    def _sayi_al(self, mesaj: str, min_deger: int, max_deger: int) -> int:
        """
        Kullanıcıdan belirli aralıkta sayı alır.
        
        Args:
            mesaj: Gösterilecek mesaj
            min_deger: Minimum değer
            max_deger: Maksimum değer
            
        Returns:
            Girilen sayı
        """
        while True:
            try:
                deger = int(input(mesaj))
                if min_deger <= deger <= max_deger:
                    return deger
                print(f"⚠️  Lütfen {min_deger} ile {max_deger} arasında bir sayı girin.")
            except ValueError:
                print("⚠️  Lütfen geçerli bir sayı girin.")
    
    def ana_menu_goster(self):
        """Ana menüyü gösterir ve kullanıcı seçimini alır."""
        while True:
            self._ekrani_temizle()
            self._baslik_goster()
            
            print("╔════════════════════════════════════════════════════════════════════╗")
            print("║                          ANA MENÜ                                  ║")
            print("╠════════════════════════════════════════════════════════════════════╣")
            print("║  1. 🧠 Konseye Gir (Beyin Fırtınası Yap)                          ║")
            print("║  2. 📝 Basit Plan Oluştur (Sadece Düzenle)                        ║")
            print("║  3. 👥 Konsey Üyelerini Görüntüle/Düzenle                         ║")
            print("║  4. ⚙️  Ayarlar                                                     ║")
            print("║  5. ❌ Çıkış                                                       ║")
            print("╚════════════════════════════════════════════════════════════════════╝")
            print()
            
            secim = self._sayi_al("Seçiminiz (1-5): ", 1, 5)
            
            if secim == 1:
                self.konseye_git()
            elif secim == 2:
                self.basit_plan_olustur()
            elif secim == 3:
                self.konsey_uyeleri_menu()
            elif secim == 4:
                self.ayarlar_menu()
            elif secim == 5:
                print("\n👋 Düşünce Konseyi'ni kullandığınız için teşekkürler!")
                print("=" * 70)
                break
    
    def konseye_git(self):
        """Konsey beyin fırtınası sürecini başlatır."""
        self._ekrani_temizle()
        print("=" * 70)
        print("🧠 KONSEYE GİRİŞ - Beyin Fırtınası")
        print("=" * 70)
        print()
        
        # Plan bilgilerini al
        baslik = self._baslik_al()
        icerik = self._plan_icerigini_al()
        
        # Plan nesnesi oluştur
        plan = Plan(baslik, icerik)
        
        print()
        print("⏳ Planınız düzenleniyor...")
        
        # İlk düzenleme (Baş Asistan)
        duzenli_icerik = self.llm_asistan.plani_duzenle(icerik)
        plan.duzenli_icerigi_ayarla(duzenli_icerik)
        
        print()
        print("✅ Plan düzenlendi!")
        print()
        
        if self._onay_al("📄 Düzenlenmiş planı görmek ister misiniz?"):
            print("\n" + "=" * 70)
            print(duzenli_icerik)
            print("=" * 70 + "\n")
            input("Devam etmek için Enter'a basın...")
        
        print()
        if self._onay_al("💾 Bu planı kaydetmek ister misiniz?"):
            turkce_yol, json_yol = self.kayit_yoneticisi.kaydet(plan)
            print(f"\n✅ Plan kaydedildi: {turkce_yol}")
        
        print()
        print("=" * 70)
        print("🎯 ŞİMDİ KONSEY DEĞERLENDİRMESİ BAŞLIYOR!")
        print("=" * 70)
        
        aktif_uyeler = self.konsey_yoneticisi.aktif_uyeleri_al()
        print(f"\n👥 {len(aktif_uyeler)} konsey üyesi planınızı değerlendirecek:")
        for uye in aktif_uyeler:
            print(f"   • {uye.ad} ({uye.rol})")
        
        print()
        if not self._onay_al("🚀 Konsey değerlendirmesini başlatmak istiyor musunuz?"):
            print("\nℹ️  Konsey değerlendirmesi iptal edildi.")
            input("Ana menüye dönmek için Enter'a basın...")
            return
        
        # Konsey beyin fırtınası
        gorusler = self.konsey_yoneticisi.beyin_firtinasi_yap(duzenli_icerik, baslik)
        
        print()
        print("=" * 70)
        print("🎉 Konsey değerlendirmesi tamamlandı!")
        print("=" * 70)
        print()
        print("📊 Sonuçlar kaydedildi ve dosya açıldı.")
        print()
        
        input("Ana menüye dönmek için Enter'a basın...")
    
    def basit_plan_olustur(self):
        """Basit plan oluşturma (konsey olmadan)."""
        self._ekrani_temizle()
        print("=" * 70)
        print("📝 BASİT PLAN OLUŞTURMA")
        print("=" * 70)
        print()
        
        baslik = self._baslik_al()
        icerik = self._plan_icerigini_al()
        
        plan = Plan(baslik, icerik)
        
        print()
        print("⏳ Planınız düzenleniyor...")
        
        duzenli_icerik = self.llm_asistan.plani_duzenle(icerik)
        plan.duzenli_icerigi_ayarla(duzenli_icerik)
        
        print()
        print("=" * 70)
        print("✨ DÜZENLENMİŞ PLAN")
        print("=" * 70)
        print()
        print(duzenli_icerik)
        print()
        print("=" * 70)
        print()
        
        if self._onay_al("💾 Bu planı kaydetmek ister misiniz?"):
            turkce_yol, json_yol = self.kayit_yoneticisi.kaydet(plan)
            print(f"\n✅ Plan kaydedildi!")
            print(f"📄 Türkçe: {turkce_yol}")
            print(f"📋 JSON: {json_yol}")
        
        print()
        input("Ana menüye dönmek için Enter'a basın...")
    
    def _baslik_al(self) -> str:
        """Kullanıcıdan plan başlığı alır."""
        while True:
            baslik = input("📝 Plan başlığı: ").strip()
            if baslik:
                return baslik
            print("⚠️  Başlık boş olamaz!")
    
    def _plan_icerigini_al(self) -> str:
        """Kullanıcıdan plan içeriğini alır."""
        print()
        print("💭 Planınızı/fikrinizi yazın (Bitirmek için boş satırda 'TAMAM' yazın):")
        print("-" * 70)
        
        satirlar = []
        while True:
            satir = input()
            if satir.strip().upper() == "TAMAM":
                break
            satirlar.append(satir)
        
        icerik = "\n".join(satirlar).strip()
        
        if not icerik:
            print("⚠️  Plan içeriği boş olamaz!")
            return self._plan_icerigini_al()
        
        return icerik
    
    def konsey_uyeleri_menu(self):
        """Konsey üyeleri yönetim menüsü."""
        while True:
            self._ekrani_temizle()
            print("=" * 70)
            print("👥 KONSEY ÜYELERİ YÖNETİMİ")
            print("=" * 70)
            print()
            
            print("Mevcut Konsey Üyeleri:")
            print("-" * 70)
            for i, uye in enumerate(self.konsey_yoneticisi.uyeler, 1):
                durum_ikonu = "✓" if uye.aktif else "✗"
                print(f"{i}. [{durum_ikonu}] {uye.ad} - {uye.rol}")
            print()
            
            print("1. Üye Aktif/Pasif Yap")
            print("2. Yeni Üye Ekle")
            print("3. Üye Detaylarını Gör")
            print("4. Ana Menüye Dön")
            print()
            
            secim = self._sayi_al("Seçiminiz (1-4): ", 1, 4)
            
            if secim == 1:
                self._uye_aktiflik_degistir()
            elif secim == 2:
                self._yeni_uye_ekle()
            elif secim == 3:
                self._uye_detaylari_goster()
            elif secim == 4:
                break
    
    def _uye_aktiflik_degistir(self):
        """Bir üyenin aktiflik durumunu değiştirir."""
        print()
        uye_no = self._sayi_al("Hangi üyenin durumunu değiştirmek istiyorsunuz? ", 
                               1, len(self.konsey_yoneticisi.uyeler))
        self.konsey_yoneticisi.uye_aktiflik_degistir(uye_no - 1)
        print()
        input("Devam etmek için Enter'a basın...")
    
    def _yeni_uye_ekle(self):
        """Yeni konsey üyesi ekler."""
        print()
        print("YENİ KONSEY ÜYESİ EKLEME")
        print("-" * 70)
        
        ad = input("Üye adı: ").strip()
        rol = input("Rolü: ").strip()
        perspektif = input("Perspektifi (kısa açıklama): ").strip()
        
        print()
        print("Prompt şablonu (plan yerine {plan} yazın):")
        print("Çok satırlı giriş için bitirmek istediğinizde 'TAMAM' yazın:")
        
        prompt_satirlar = []
        while True:
            satir = input()
            if satir.strip().upper() == "TAMAM":
                break
            prompt_satirlar.append(satir)
        
        prompt_sablonu = "\n".join(prompt_satirlar)
        
        yeni_uye = KonseyUyesi(ad, rol, perspektif, prompt_sablonu)
        self.konsey_yoneticisi.uye_ekle(yeni_uye)
        
        print()
        input("Devam etmek için Enter'a basın...")
    
    def _uye_detaylari_goster(self):
        """Bir üyenin detaylarını gösterir."""
        print()
        uye_no = self._sayi_al("Hangi üyenin detaylarını görmek istiyorsunuz? ", 
                               1, len(self.konsey_yoneticisi.uyeler))
        
        uye = self.konsey_yoneticisi.uyeler[uye_no - 1]
        
        print()
        print("=" * 70)
        print(f"AD: {uye.ad}")
        print(f"ROL: {uye.rol}")
        print(f"DURUM: {'Aktif' if uye.aktif else 'Pasif'}")
        print()
        print(f"PERSPEKTİF:")
        print(uye.perspektif)
        print()
        print("PROMPT ŞABLONU:")
        print("-" * 70)
        print(uye.prompt_sablonu)
        print("=" * 70)
        print()
        
        input("Devam etmek için Enter'a basın...")
    
    def ayarlar_menu(self):
        """Ayarlar menüsü."""
        while True:
            self._ekrani_temizle()
            print("=" * 70)
            print("⚙️  AYARLAR")
            print("=" * 70)
            print()
            
            api_key = self.ayarlar_yoneticisi.api_key_al()
            if api_key:
                api_durum = f"✓ Kayıtlı ({api_key[:10]}...{api_key[-4:]})"
            else:
                api_durum = "✗ Kayıtlı değil"
            
            print(f"API Anahtarı: {api_durum}")
            print(f"Model: {self.ayarlar_yoneticisi.ayar_goster('model')}")
            print(f"Otomatik Dosya Aç: {self.ayarlar_yoneticisi.ayar_goster('otomatik_dosya_ac')}")
            print()
            
            print("1. API Anahtarını Değiştir")
            print("2. Model Değiştir")
            print("3. Otomatik Dosya Açma (Aç/Kapat)")
            print("4. Ana Menüye Dön")
            print()
            
            secim = self._sayi_al("Seçiminiz (1-4): ", 1, 4)
            
            if secim == 1:
                self._api_key_degistir()
            elif secim == 2:
                self._model_degistir()
            elif secim == 3:
                self._otomatik_dosya_ac_degistir()
            elif secim == 4:
                break
    
    def _api_key_degistir(self):
        """API anahtarını değiştirir."""
        print()
        print("Yeni API anahtarınızı girin:")
        yeni_key = input("GEMINI_API_KEY: ").strip()
        
        if yeni_key:
            if self.ayarlar_yoneticisi.api_key_ayarla(yeni_key):
                print("\n✅ API anahtarı başarıyla güncellendi!")
                print("ℹ️  Değişikliğin etkili olması için uygulamayı yeniden başlatın.")
            else:
                print("\n❌ API anahtarı güncellenemedi!")
        
        print()
        input("Devam etmek için Enter'a basın...")
    
    def _model_degistir(self):
        """Kullanılan modeli değiştirir."""
        print()
        print("Mevcut Modeller:")
        print("\n🔷 Gemini 2.5 Modelleri (En Güncel):")
        print("1. gemini-flash-latest (Hızlı, Ücretsiz)")
        print("2. gemini-pro-latest (Güçlü, Ücretli)")
        print("3. gemini-2.0-flash-exp (Deneysel)")
        print("4. gemini-flash-lite-latest (Hafif, Hızlı)")
        print("\n🔶 Gemma 3 (Açık Kaynak - Yeni!):")
        print("5. gemma-3-27b-it (27B parametre, Güçlü)")
        print("6. gemma-3-12b-it (12B parametre, Hızlı)")
        print("7. gemma-3-4b-it (4B parametre, Çok Hızlı)")
        print("\n🌐 OpenRouter (Düşük Ücretli):")
        print("8. openrouter/google/gemma-2-9b-it (Ucuz)")
        print("9. openrouter/meta-llama/llama-3.2-3b-instruct (Çok Ucuz)")
        
        secim = self._sayi_al("\nSeçim (1-9): ", 1, 9)
        
        modeller = {
            1: "gemini-flash-latest",
            2: "gemini-pro-latest",
            3: "gemini-2.0-flash-exp",
            4: "gemini-flash-lite-latest",
            5: "gemma-3-27b-it",
            6: "gemma-3-12b-it",
            7: "gemma-3-4b-it",
            8: "openrouter/google/gemma-2-9b-it",
            9: "openrouter/meta-llama/llama-3.2-3b-instruct"
        }
        
        yeni_model = modeller[secim]
        self.ayarlar_yoneticisi.ayar_degistir('model', yeni_model)
        print(f"\n✅ Model {yeni_model} olarak ayarlandı!")
        
        if yeni_model.startswith('openrouter/'):
            print("\n⚠️  OpenRouter modelleri için .env dosyasına OPENROUTER_API_KEY eklemeyi unutmayın!")
        
        print("ℹ️  Değişikliğin etkili olması için uygulamayı yeniden başlatın.")
        
        print()
        input("Devam etmek için Enter'a basın...")
    
    def _otomatik_dosya_ac_degistir(self):
        """Otomatik dosya açma ayarını değiştirir."""
        mevcut = self.ayarlar_yoneticisi.ayar_goster('otomatik_dosya_ac')
        yeni = not mevcut
        self.ayarlar_yoneticisi.ayar_degistir('otomatik_dosya_ac', yeni)
        durum = "açık" if yeni else "kapalı"
        print(f"\n✅ Otomatik dosya açma {durum}!")
        print()
        input("Devam etmek için Enter'a basın...")


def main():
    """Programın giriş noktası."""
    try:
        uygulama = DusunceKonseyi()
        uygulama.ana_menu_goster()
    except KeyboardInterrupt:
        print("\n\n⚠️  Program kullanıcı tarafından sonlandırıldı.")
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
