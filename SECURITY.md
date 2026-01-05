# Güvenlik Politikası

## Güvenlik Açıklarını Bildirme

Düşünce Konseyi projesinde güvenlik açığı bulduğunuzu düşünüyorsanız, lütfen sorumlu bir şekilde bildirin.

### Bildirme Süreci

1. **GitHub Issues'da açık güvenlik bildirimi YAPMAYIN**
2. Bunun yerine, güvenlik açığını özel olarak bildirin:
   - GitHub Security Advisory kullanın
   - Veya proje sahibine direkt ulaşın

### Bildirmeniz Gereken Bilgiler

- Güvenlik açığının türü
- Güvenlik açığının konumu (dosya adı, satır numarası)
- Güvenlik açığını tetiklemek için gereken adımlar
- Etkisi ve potansiyel sonuçları
- Varsa, güvenlik açığını göstermek için PoC kodu

### Yanıt Süresi

- İlk yanıt: 48 saat içinde
- Düzeltme süresi: Ciddiyete göre değişir
  - Kritik: 7 gün
  - Yüksek: 30 gün
  - Orta: 90 gün

## Güvenlik İyi Pratikleri

### API Anahtarları

- ⚠️ **ASLA** API anahtarlarınızı kod içine yazmayın
- `.env` dosyasını kullanın
- `.env` dosyasını Git'e commit etmeyin
- `.env.example` dosyasını kullanarak şablon oluşturun

### Kişisel Veriler

- `ayarlar.json` - API anahtarı bilgisi içerir
- `konsey_uyeler.json` - Özel prompt'lar içerebilir
- `plans/` - Kişisel planlar
- `konsey_kayitlari/` - Analiz sonuçları

Bu dosyalar `.gitignore` ile korunmaktadır.

## Desteklenen Versiyonlar

| Versiyon | Destek Durumu       |
| -------- | ------------------- |
| 2.1.x    | ✅ Tam destek       |
| 2.0.x    | ⚠️ Güvenlik yamaları|
| < 2.0    | ❌ Destek yok       |

## Bilinen Güvenlik Konuları

### API Anahtarı Güvenliği

- API anahtarlarınız hassas bilgilerdir
- Başkalarıyla paylaşmayın
- Düzenli olarak yenileyin
- Rate limiting uygulanan servisleri kullanın

### LLM Prompt Injection

- Kullanıcı girdilerini dikkatli kullanın
- Prompt injection saldırılarına karşı dikkatli olun
- Sistem prompt'larını koruyun

## Teşekkürler

Güvenlik açıklarını sorumlu bir şekilde bildiren herkese teşekkür ederiz! 🙏
