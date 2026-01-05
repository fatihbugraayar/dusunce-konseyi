# Katkıda Bulunma Rehberi

Düşünce Konseyi projesine katkıda bulunmak istediğiniz için teşekkür ederiz! 🎉

## Nasıl Katkıda Bulunabilirsiniz?

### 1. Hata Bildirimi (Bug Report)
- GitHub Issues'da yeni bir issue açın
- Hatayı detaylı açıklayın
- Mümkünse hata mesajını ve ekran görüntüsünü ekleyin
- Kullandığınız Python versiyonunu ve işletim sistemini belirtin

### 2. Özellik Önerisi (Feature Request)
- GitHub Issues'da "enhancement" etiketi ile issue açın
- Özelliği detaylı açıklayın
- Kullanım senaryolarını paylaşın
- Varsa mockup veya örnek ekleyin

### 3. Kod Katkısı (Pull Request)

#### Başlamadan Önce
1. Projeyi fork edin
2. Yeni bir branch oluşturun: `git checkout -b feature/yeni-ozellik`
3. Değişikliklerinizi yapın
4. Commit edin: `git commit -am 'Yeni özellik: ...'`
5. Branch'inizi push edin: `git push origin feature/yeni-ozellik`
6. Pull Request açın

#### Kod Standartları
- Python PEP 8 standartlarına uyun
- Türkçe yorum satırları kullanın
- Fonksiyonlara docstring ekleyin
- Değişken ve fonksiyon isimleri Türkçe olmalı

#### Test
- Değişikliklerinizi test edin
- Yeni özellikler için test senaryoları ekleyin

### 4. Yeni Konsey Üyesi Ekleme
Yeni bir konsey üyesi karakteri eklemek isterseniz:
- `konsey_uyesi.py` dosyasındaki `VarsayilanKonseyUyeleri` sınıfına ekleyin
- Prompt şablonunu özenle hazırlayın
- Türkçe dilbilgisi kurallarını ekleyin
- 500 karakter sınırlamasını belirtin

### 5. Yeni LLM Provider Ekleme
Yeni bir LLM sağlayıcısı eklemek isterseniz:
- `llm_asistan.py` dosyasını güncelleyin
- Provider tespiti ekleyin
- API çağrısı metodunu ekleyin
- Hata yönetimi ekleyin

## Kod İnceleme Süreci

Pull request'iniz:
1. Otomatik testlerden geçmelidir (varsa)
2. En az bir proje sahibi tarafından incelenmelidir
3. Kod standartlarına uygun olmalıdır
4. Dokümantasyon güncellenmelidir

## Davranış Kuralları

- Saygılı ve yapıcı olun
- Eleştirilerinizi nazik bir dille yapın
- Farklı görüşlere açık olun
- İşbirliği yapın

## İletişim

- **Issues**: Hata bildirimi ve öneriler için
- **Discussions**: Genel tartışmalar için
- **Pull Requests**: Kod katkıları için

## Teşekkürler! 🙏

Her türlü katkı değerlidir:
- Kod yazmak
- Dokümantasyon düzenlemek
- Hata bulmak
- Öneride bulunmak
- Projeyi paylaşmak

Katkılarınız için teşekkür ederiz! ❤️
