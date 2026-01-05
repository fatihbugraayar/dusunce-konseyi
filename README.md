# Düşünce Konseyi v2.1

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: PEP 8](https://img.shields.io/badge/code%20style-PEP%208-orange.svg)](https://www.python.org/dev/peps/pep-0008/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

🧠 **LLM destekli çoklu perspektif beyin fırtınası ve fikir geliştirme platformu**

Fikirlerinizi 7 farklı perspektiften değerlendirin! Gemini, Gemma 3 ve OpenRouter modellerini kullanarak kapsamlı analizler alın.

> ⚠️ **Önemli:** Google Gemini API'si `google-generativeai` paketinden `google-genai` paketine geçiş yapıyor. Yakında güncellenecek.

## ✨ Özellikler

### Konsey Sistemi
- **7 Farklı Konsey Üyesi** - Her biri kendine özgü perspektifle:
  - 🎓 **Baş Asistan**: Fikirleri düzenler ve yapılandırır
  - 💰 **Finansalcı**: Finansal açıdan analiz eder
  - ⚖️ **Avukat**: Yasal uygunluğu değerlendirir
  - 👤 **Halk**: Halk perspektifinden bakar
  - 💎 **Zengin**: Üst gelir grubu gözüyle inceler
  - 👔 **Memur**: Risk ve güvenlik odaklı değerlendirir
  - 📢 **Reklamcı**: Pazarlama stratejisi geliştirir

### Ana Özellikler
- ✅ Nesne tabanlı, modüler mimari (OOP)
- ✅ Türkçe arayüz ve kapsamlı yorum satırları
- ✅ **Çoklu LLM Desteği**: Gemini, Gemma 3, OpenRouter
- ✅ **Düşük maliyetli modeller**: OpenRouter entegrasyonu
- ✅ Çoklu perspektiften fikir analizi (500 karakter kısa görüşler)
- ✅ **HTML rapor oluşturma** (güzel CSS tasarımı)
- ✅ JSON ve TXT yedek dosyalar
- ✅ **Otomatik tarayıcıda açılma**
- ✅ Konsey üyelerini özelleştirme
- ✅ Ayarlar yönetimi
- ✅ Açık kaynak uyumlu yapı

## 🚀 Kurulum

1. **Bağımlılıkları yükleyin:**
```bash
pip install -r requirements.txt
```

2. **API Anahtarı ayarlayın:**

`.env` dosyası oluşturun:
```
# Gemini modelleri için (zorunlu)
GEMINI_API_KEY=your_gemini_api_key_here

# OpenRouter modelleri için (opsiyonel)
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

Veya uygulama içinden Ayarlar menüsünden ekleyin.

## 🤖 Desteklenen Modeller

### 🔷 Gemini 2.5 Modelleri (Google AI - En Güncel)
- `gemini-flash-latest` - Hızlı, ücretsiz (otomatik güncellenen sürüm)
- `gemini-pro-latest` - Güçlü, ücretli (otomatik güncellenen sürüm)
- `gemini-2.0-flash-exp` - Deneysel, en yeni özellikler
- `gemini-flash-lite-latest` - Hafif, optimize, çok hızlı

### 🔶 Gemma 3 Modelleri (Açık Kaynak - YENİ! 🎉)
- `gemma-3-27b-it` - 27 milyar parametre (en güçlü)
- `gemma-3-12b-it` - 12 milyar parametre (dengeli)
- `gemma-3-4b-it` - 4 milyar parametre (çok hızlı)

### 🌐 OpenRouter Modelleri (Düşük Ücretli)
- `openrouter/google/gemma-2-9b-it` - $0.00003/1K token
- `openrouter/meta-llama/llama-3.2-3b-instruct` - Çok ucuz

**Not:** OpenRouter modellerini kullanmak için [OpenRouter](https://openrouter.ai/) hesabı oluşturun.

## 📖 Kullanım

```bash
python main.py
```

### Ana Menü

1. **🧠 Konseye Gir** - Tam beyin fırtınası deneyimi
   - Planınızı girin
   - Otomatik düzenleme
   - 7 konsey üyesinden görüş alın
   - Detaylı rapor oluşturun

2. **📝 Basit Plan Oluştur** - Hızlı plan düzenleme
   - Sadece düzenleme, konsey olmadan

3. **👥 Konsey Üyelerini Yönet**
   - Üyeleri aktif/pasif yapın
   - Yeni üye ekleyin
   - Prompt'ları özelleştirin

4. **⚙️ Ayarlar**
   - API anahtarını değiştirin
   - Model seçin (Gemini/Gemma/OpenRouter)
   - Otomatik dosya açma ayarı

## 📂 Proje Yapısı

```
dusunce-konseyi/
├── main.py                 # Ana uygulama
├── plan.py                 # Plan veri modeli
├── kayit_yoneticisi.py     # Dosya kayıt işlemleri
├── llm_asistan.py          # Gemini + OpenRouter API entegrasyonu
├── konsey_uyesi.py         # Konsey üyesi sınıfı (7 üye)
├── konsey_yoneticisi.py    # Konsey yönetimi + HTML rapor
├── ayarlar_yoneticisi.py   # Ayarlar yönetimi
├── plans/                  # Basit planlar (TXT + JSON)
└── konsey_kayitlari/       # Konsey raporları (HTML + JSON + TXT)
```

## 📊 Rapor Formatları

### HTML Rapor (Birincil)
- 🎨 Güzel CSS tasarımı
- 📱 Mobil responsive
- 🌐 Tarayıcıda otomatik açılır
- 🎯 Renkli konsey üyesi kartları
- 📋 Başlık, tarih, katılımcı bilgileri

### JSON Rapor
- 💾 Veri işleme için yapılandırılmış
- 🔄 Diğer sistemlerle entegrasyon
- 📤 LLM'lere gönderilebilir format

### TXT Rapor
- 📄 Yedek metin dosyası
- 📖 İnsan tarafından okunabilir
- 💾 Basit kayıt

## 🎯 Kullanım Senaryoları

### İş Fikri Değerlendirme
Yeni bir iş fikriniz var? Konseye sunun ve:
- Finansal fizibilite analizi
- Yasal uygunluk kontrolü
- Farklı müşteri segmentlerinden geri bildirim
- Pazarlama stratejisi önerileri

### Proje Planlama
Bir proje mi başlatacaksınız? Konsey:
- Riskleri değerlendirir
- Farklı perspektiflerden öneriler sunar
- Eksiklikleri tespit eder
- Kapsamlı bir yol haritası oluşturur

## 🔧 Özelleştirme

### Yeni Konsey Üyesi Ekleme

Uygulama içinden menüden ekleyebilir veya `konsey_uyesi.py` dosyasını düzenleyebilirsiniz:

```python
KonseyUyesi(
    ad="Teknoloji Uzmanı",
    rol="Teknik Danışman",
    perspektif="Teknik fizibilite ve teknoloji seçimi",
    prompt_sablonu="Sen bir teknoloji danışmanısın..."
)
```

## 🔑 API Anahtarları

### Gemini API
Ücretsiz API anahtarı için: [Google AI Studio](https://makersuite.google.com/app/apikey)

### OpenRouter API
Düşük ücretli modeller için: [OpenRouter](https://openrouter.ai/keys)
- Aylık $5 kredi ile başlayabilirsiniz
- Kullandığınız kadar öde modeli

## 📝 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! 

- 🐛 Hata bildirimi için [Issues](https://github.com/kullanici-adi/dusunce-konseyi/issues) açın
- 💡 Yeni özellik önerileri için [Discussions](https://github.com/kullanici-adi/dusunce-konseyi/discussions) kullanın
- 🔧 Kod katkısı için [Pull Request](https://github.com/kullanici-adi/dusunce-konseyi/pulls) gönderin

Detaylı bilgi için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını okuyun.

## ⭐ Destek

Projeyi beğendiyseniz yıldız (⭐) vermeyi unutmayın!

## 📧 İletişim

- **GitHub Issues**: Hata bildirimi ve öneriler
- **GitHub Discussions**: Genel tartışmalar
- **Pull Requests**: Kod katkıları

## 👨‍💻 Geliştirici

Bu proje, fikirlerinizi farklı perspektiflerden değerlendirerek daha iyi kararlar almanıza yardımcı olmak için geliştirilmiştir.

## 🙏 Teşekkürler

- Google Gemini API
- OpenRouter
- Tüm katkıda bulunanlara ❤️

## 🎉 Özellikler (Yakında)

- [ ] LLM'ler arası tartışma/beyin fırtınası
- [ ] Görüşlerin birleştirilmesi ve sonuç özeti
- [ ] Oy sistemi (üyeler birbirlerini değerlendirir)
- [ ] Web arayüzü
- [ ] Geçmiş planları görüntüleme
- [ ] PDF rapor çıktısı
