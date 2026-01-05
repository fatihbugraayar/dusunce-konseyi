# Düşünce Konseyi v2.0

🧠 **LLM destekli çoklu perspektif beyin fırtınası ve fikir geliştirme platformu**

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
- ✅ Gemini API entegrasyonu
- ✅ Çoklu perspektiften fikir analizi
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
GEMINI_API_KEY=your_gemini_api_key_here
```

Veya uygulama içinden Ayarlar menüsünden ekleyin.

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
   - Model seçin (flash/pro)
   - Otomatik dosya açma ayarı

## 📂 Proje Yapısı

```
dusunce-konseyi/
├── main.py                 # Ana uygulama
├── plan.py                 # Plan veri modeli
├── kayit_yoneticisi.py     # Dosya kayıt işlemleri
├── llm_asistan.py          # Gemini API entegrasyonu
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

## 🔑 Gemini API Anahtarı

Ücretsiz API anahtarı için: [Google AI Studio](https://makersuite.google.com/app/apikey)

## 📝 Lisans

MIT License - Açık kaynak, özgürce kullanabilirsiniz.

## 🤝 Katkıda Bulunma

Pull request'ler hoş gelir! Büyük değişiklikler için önce issue açın.

## 🎉 Özellikler (Yakında)

- [ ] LLM'ler arası tartışma/beyin fırtınası
- [ ] Görüşlerin birleştirilmesi ve sonuç özeti
- [ ] Oy sistemi (üyeler birbirlerini değerlendirir)
- [ ] Web arayüzü
- [ ] Geçmiş planları görüntüleme
- [ ] PDF rapor çıktısı
