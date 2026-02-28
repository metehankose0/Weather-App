# 🌤️ Hava Durumu Uygulaması

Bu proje, Python ve Tkinter kullanılarak geliştirilmiş, modern ve kullanıcı dostu bir arayüze sahip anlık hava durumu uygulamasıdır. Açık kaynaklı **OpenWeatherMap API** kullanılarak gerçek zamanlı veriler (Sıcaklık, Durum, İkon) ekrana anlık olarak yansıtılır.

## ✨ Özellikler

- **Canlı İkon Gösterimi:** Hava durumu ikonları anlık olarak internetten belleğe indirilerek görselleştirilir.
- **Hata Toleransı (Error Handling):** Bilinmeyen şehir girildiğinde veya internet bağlantısı koptuğunda kullanıcıya anlamlı hatalar / uyarılar gösterir (Tkinter Messagebox).
- **UX Geliştirmeleri:** 
  - Arama yapmak için sadece klavyeden **"Enter"** tuşuna basılması yeterlidir.

## 🛠️ Kurulum ve Çalıştırma

### 1. Gereksinimleri Yükleyin
Uygulamanın çalışması için sisteminizde Python 3.x yüklü olmalıdır. Ardından gerekli harici kütüphaneleri indirmek için terminal veya komut istemcisinde şu komutu çalıştırın:
```bash
pip install requests python-dotenv pillow
```

### 2. API Anahtarınızı Tanımlayın
Uygulamanın hava durumunu çekebilmesi için OpenWeatherMap'ten ücretsiz bir API anahtarına ihtiyacı vardır. 
Uygulamanın ana dizininde (kod dosyasıyla aynı yerde) bir **`.env`** dosyası oluşturun ve içine şu satırı ekleyin:
```env
API_KEY=sizin_kendi_api_anahtariniz_buraya_gelecek
```

### 3. Çalıştırın
Tüm hazırlıkları yaptıktan sonra terminalden veya doğrudan editörünüz üzerinden kodu çalıştırın:
```bash
python HavaDurumu.py
```

## 📚 Kullanılan Teknolojiler

- **Python 3:** Ana programlama dili.
- **Tkinter:** Masaüstü arayüz (GUI) tasarımı.
- **Pillow (PIL):** İnternetten gelen ikon görsellerinin arayüze işlenmesi.
- **Requests:** HTTP üzerinden API'den JSON ve resim verisi çekilmesi.
- **python-dotenv:** Gizli anahtarların (`.env`) güvenli bir şekilde yönetilmesi.

---
