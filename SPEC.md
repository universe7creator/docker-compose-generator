# SPEC.md — Docker Compose Generator Pro

## 1. Kullanıcı Hikayesi

**Kim kullanır?** Backend geliştiricileri, DevOps mühendisleri, full-stack geliştiriciler
**Ne elde eder?** Hızlıca Docker Compose dosyası oluşturur, servis ekleme/çıkarma yapar, port/volume tanımlar, YAML preview ile anında doğrular ve dosyayı indirir.
**Problem:** docker-compose.yml yazmak manuel ve hata yapmaya açık — bu araç üretkenliği 10x artırır.

---

## 2. UI Layout

```
┌──────────────────────────────────────────────────────────────────┐
│  [Logo] Docker Compose Generator Pro    [$19 BUY]  [Download ↓] │
├──────────────────────────────────────────────────────────────────┤
│  [Template Gallery: Web+DB | Redis | MERN | LAMP | Node | ...]  │
├─────────────────────────┬──────────────────────────────────────┤
│     SERVICE FORM        │         YAML PREVIEW                  │
│                         │                                       │
│  Service Name: [____]   │  version: "3.8"                      │
│  Image:       [____]   │  services:                            │
│  Ports:       [____]   │    web:                               │
│  Volumes:     [____]   │      image: nginx:latest              │
│  Env Vars:   [____]   │      ports:                            │
│  Depends On:  [____]   │        - "80:80"                      │
│  Restart:     [▼____]   │      volumes:                         │
│                         │        - ./data:/var/www/html         │
│  [+ Add Service]        │                                       │
│                         │                                       │
│  ─────────────────────  │                                       │
│  ACTIVE SERVICES        │                                       │
│  ☑ web  [Edit][Delete] │                                       │
│  ☑ db   [Edit][Delete] │                                       │
│                         │                                       │
├─────────────────────────┴──────────────────────────────────────┤
│  Port & Volume Summary: web: 80→8080 | db: 5432 | redis: 6379  │
└──────────────────────────────────────────────────────────────────┘
```

### Renk Paleti
- **Arka plan:** #0d1117 (GitHub dark)
- **Panel arka plan:** #161b22
- **Border:** #30363d
- **Primary accent:** #58a6ff (mavi)
- **Success:** #3fb950 (yeşil)
- **Warning:** #d29922
- **Text primary:** #e6edf3
- **Text secondary:** #8b949e
- **Code/YAML:** #c9d1d9

### Tipografi
- **Font:** Inter (UI), JetBrains Mono (code/YAML)
- **Başlık:** 18px bold
- **Body:** 14px
- **Code:** 13px monospace

---

## 3. Özellikler & Acceptance Criteria

### 3.1 Servis Ekleme Formu
- **Giriş alanları:** Service name (zorunlu), Image (zorunlu), Ports (host:container formatı), Volumes (host:container formatı), Environment Variables (KEY=value, her satır bir değişken), Depends On (diğer servis isimleri, virgülle ayır), Restart Policy (no, always, on-failure, unless-stopped)
- **Validation:** Boş name/image = kırmızı uyarı, ports/volumes regex kontrolü
- **AC:** Form doldurulup Add Service denildiğinde servisler listeye eklenir ve YAML anında güncellenir

### 3.2 Anlık YAML Preview
- **AC:** Servis eklendiğinde, silindiğinde veya düzenlendiğinde YAML 100ms içinde güncellenir
- **Docker Compose v3.8** syntax kullanılır
- **2 space** indentation
- **Syntax highlighting:** key'ler mavi, değerler beyaz, comment'ler gri
- **Kopyalama butonu:** YAML panosuna kopyalanır

### 3.3 Template Gallery
- **Şablonlar:**
  - **Web + DB:** Nginx + PostgreSQL
  - **Redis Stack:** Redis + Redis Commander
  - **MERN:** Node.js + MongoDB + React (proxy)
  - **LAMP:** Apache + PHP + MySQL
  - **Node.js API:** Node + Express + PostgreSQL
  - **Python Flask:** Flask + Redis + PostgreSQL
  - **Minimal:** Sadece Nginx
- **AC:** Şablon seçildiğinde mevcut servisler temizlenir ve şablon servisleri yüklenir, YAML güncellenir

### 3.4 Port & Volume Visualizer
- **AC:** Alt bar'da tüm servislerin port ve volume'lerini tek satırda gösterir
- **Format:** `servis: hostPort→containerPort | volumeMount` şeklinde

### 3.5 Download
- **AC:** İndir butonu `docker-compose.yml` dosyasını tarayıcıya indirir
- **Dosya adı:** docker-compose.yml
- **MIME type:** text/yaml

### 3.6 Buy Button
- **AC:** Tıklandığında yeni sekmede Polar checkout URL'ine gider
- **Checkout URL:** Polar entegrasyonu ile sonra eklenecek (şimdilik placeholder)

---

## 4. Fiyatlandırma

- **Fiyat:** $19 (tek fiyat)
- **Buy button:** Sağ üst köşede her zaman görünür
- **Checkout URL:** Sonra polar_checkout_sync.py ile eklenecek

---

## 5. Teknik Detaylar

- **Stack:** Tek dosya HTML + inline CSS + inline JS
- **Kod yapısı:** Vanilla JS, ES6+, class tabanlı state yönetimi
- **YAML üretimi:** Manuel string template (js-yaml kütüphanesi yok, native string manipulation)
- **Responsive:** 768px+ breakpoint, mobilde form ve preview alt alta
- **Erişilebilirlik:** label, placeholder, aria-label kullanılır
