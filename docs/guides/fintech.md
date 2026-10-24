# 💳 Fintech & Ödeme Sistemleri Rehberi

Türkiye, gelişmiş bankacılık altyapısı, genç nüfusu ve güçlü regülasyon çerçevesiyle Avrupa ve Orta Doğu'nun en dinamik finansal teknoloji (Fintech) merkezlerinden biridir.

## 🏦 Sektörün Ana Dikeyleri

### 1. Ödeme ve Elektronik Para Kuruluşları (6493 Sayılı Kanun)
TCMB (Türkiye Cumhuriyet Merkez Bankası) lisansıyla faaliyet gösteren kuruluşlar hem bireysel dijital cüzdan hem de e-ticaret sanal POS pazarını domine etmektedir:
- **Dijital Cüzdan & Süper Uygulamalar**: `Papara`, `Param`, `Paycell`, `Sipay`, `Ozan`.
- **Ödeme Geçitleri & Orkestrasyon**: `Iyzico`, `PayTR`, `Lidio`, `Moka`, `Craftgate`, `United Payment`.

### 2. Yatırım Teknolojileri (WealthTech) ve Kripto
Sermaye piyasalarına erişimi demokratikleştiren yüksek trafikli ve düşük gecikmeli platformlar:
- **Borsa & Yatırım**: `Midas` (BIST ve ABD borsaları).
- **Kripto & Blokzinciri**: `BtcTurk`, `Paribu`, `BiLira`.

### 3. Bankacılık Altyapısı (Core Banking) ve Açık Bankacılık
- **Yeni Nesil Bankacılık**: `Fimple`, `Dgpays`, `Colendi`, `Enqura`.
- **Tedarikçi Finansmanı**: `Figopara`.
- **Ulusal Altyapı**: `BKM` (TROY, FAST, Açık Bankacılık Geçidi - BKM API).

## 🛠️ Aranan Mühendislik Yetkinlikleri

Fintech sektörü; yüksek erişilebilirlik (High Availability), sıfır veri kaybı ve sıkı güvenlik standartları gerektirir:
- **Backend Dilleri**: Kurumsal bankacılık ve ödeme sistemlerinde ağırlıklı olarak **Java (Spring Boot)**, **.NET Core (C#)** ve yüksek performanslı mikroservislerde **Go (Golang)** tercih edilir.
- **Dağıtık Sistemler ve Mesajlaşma**: `Apache Kafka`, `RabbitMQ`, `Redis` ve Event-Driven Architecture (Olay Güdümlü Mimari).
- **Veritabanı Tutarlılığı**: ACID prensipleri, `PostgreSQL`, `Oracle`, dağıtık kilit mekanizmaları (Distributed Locks) ve Idempotency (aynı işlemin mükerrer çekim yaratmaması) tasarımı.
- **Güvenlik ve Uyumluluk**: `PCI-DSS` standartları, `ISO 27001`, KVKK, kriptografi ve güvenli API tasarımı (OAuth2, mTLS).

## 💡 Sektöre Giriş İpuçları
- Bankaların teknoloji şirketlerinin (`Garanti BBVA Teknoloji`, `Yapı Kredi Teknoloji`, `İş Bankası / Softtech`, `Akbank Teknoloji`, `QNB eFinans`) yeni mezun ve bootcamp programlarını takip edin.
- Çoklu para birimi muhasebesi (Double-Entry Bookkeeping), idempotent ödeme API'si veya açık bankacılık entegrasyonu içeren örnek bir mikroservis projesi geliştirmek teknik mülakatlarda büyük avantaj sağlar.
