# Changelog

Düşünce Konseyi projesindeki tüm önemli değişiklikler bu dosyada belgelenmiştir.

Format [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) standardına dayanmaktadır.

## [2.1.0] - 2026-01-05

### ✨ Eklenenler

- **Çoklu LLM Desteği**
  - OpenRouter entegrasyonu
  - Gemini 2.5 modelleri
  - Gemma 3 modelleri (27B, 12B, 4B)
  - 9 farklı model seçeneği

- **Gelişmiş Türkçe Desteği**
  - Tüm prompt'lara güçlü Türkçe kuralları eklendi
  - "DİL KURALLARI" bölümü her prompt'a entegre edildi
  - Türkçe karakter kullanımı zorunlu hale getirildi
  - Anlamsız cümle oluşumunu engelleyen kurallar

- **GitHub Release Hazırlığı**
  - MIT LICENSE dosyası
  - CONTRIBUTING.md (katkı rehberi)
  - SECURITY.md (güvenlik politikası)
  - CHANGELOG.md (bu dosya)
  - .github/workflows/python-tests.yml (CI/CD)
  - ayarlar.json.example (örnek yapılandırma)

- **OpenRouter Özellikleri**
  - Düşük maliyetli model seçenekleri
  - `max_tokens` parametresi (1000)
  - Detaylı hata mesajları
  - 45 saniye timeout

### 🔧 İyileştirmeler

- **Hata Yönetimi**
  - OpenRouter API için detaylı hata mesajları
  - Timeout kontrolü iyileştirildi (45 saniye)
  - HTTP status code kontrolü eklendi
  - Exception handling genişletildi

- **Windows Konsol Uyumluluğu**
  - Emoji sorunları çözüldü
  - Print mesajları ASCII uyumlu hale getirildi
  - Türkçe karakter desteği iyileştirildi

- **Prompt Optimizasyonu**
  - 500 karakter sınırlaması tüm görüşlere uygulandı
  - Kısa ve öz yanıt alma mekanizması
  - Provider bazlı API çağrısı seçimi

### 🐛 Düzeltmeler

- Model seçimi artık ayarlardan doğru yükleniyor
- LLMAsistan başlatırken model_name parametresi eklendi
- Provider kontrolü tüm API çağrılarına eklendi
- Gemini model adları güncellendi (404 hatası düzeltildi)

### 🔄 Değişiklikler

- `requirements.txt` - requests kütüphanesi eklendi
- `.gitignore` - ayarlar.json ve konsey_uyeler.json eklendi
- `.env.example` - OPENROUTER_API_KEY eklendi
- `README.md` - Badge'ler ve dokümantasyon güncellendi

## [2.0.0] - 2025-12-31

### ✨ Eklenenler

- İlk tam sürüm
- 7 konsey üyesi sistemi
- Gemini API entegrasyonu
- HTML rapor oluşturma
- JSON ve TXT yedek formatları
- Otomatik tarayıcıda açılma
- Konsey üyesi yönetimi
- Ayarlar sistemi

### 🎯 Özellikler

- Baş Asistan - Plan düzenleme
- Finansalcı - Finansal analiz
- Avukat - Hukuki değerlendirme
- Halk - Halk perspektifi
- Zengin - Üst segment perspektifi
- Memur - Risk odaklı değerlendirme
- Reklamcı - Pazarlama stratejisi

## [1.0.0] - 2025-12-15

### ✨ Eklenenler

- Temel proje yapısı
- Gemini API bağlantısı
- Basit plan oluşturma
- Konsol arayüzü

---

## Semboller

- ✨ Yeni özellik
- 🔧 İyileştirme
- 🐛 Hata düzeltmesi
- 🔄 Değişiklik
- ⚠️ Uyarı
- ❌ Kaldırılan
- 🔒 Güvenlik
