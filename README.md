# NurClipper - AI YouTube Shorts Automation Platform

![NurClipper Logo](logo.png)

**NurClipper** adalah aplikasi web-based yang mengotomatisasi proses pembuatan konten YouTube Shorts dan Facebook Reels dari video podcast atau konten panjang. Menggunakan kecerdasan buatan (Gemini AI) untuk analisis konten, FFmpeg untuk pemotongan video, dan integrasi langsung dengan YouTube API dan Facebook Graph API untuk upload.

## 📊 Changelog Cepat

| Versi | Tanggal | Perubahan Utama |
|-------|---------|-----------------|
| **2.4.1** | December 2026 | Fix download "Requested format is not available" (hapus `player_client` paksa), retry otomatis error transient 403/429 dengan backoff |
| **2.4.0** | August 2026 | Auto-check & update yt-dlp (notifikasi startup + tombol di Pengaturan), fix download HTTP 403, fix exit code tahap download |
| **2.3.0** | July 2026 | Facebook Reels upload (Resumable Upload API), cleanup unused files |
| **2.2.0** | June 2026 | Pipeline auto-recovery, error handling overhaul, reset API, periodic stale cleanup, safety improvements |
| **2.1.0** | June 2026 | Durasi max 59 detik, auto-refresh token, encoding fix, database schema update, start.bat, start_debug.bat |
| **2.0.0** | May 2026 | Web-based app, dark/light theme, real-time SSE, scheduler |

---

## 🎯 Fitur Utama

### 🤖 **AI-Powered Content Analysis**
- **Gemini 2.5 Flash** untuk analisis konten otomatis
- **Deteksi momen viral** dengan algoritma few-shot learning
- **Generasi judul menarik** dengan formula viral (pertanyaan mengejutkan, angka spesifik, konflik)
- **Hashtag berlapis** (mega-viral + topik spesifik + niche)
- **Deskripsi optimasi SEO** untuk engagement maksimal

### 🎬 **Video Processing Pipeline**
- **4-Tahap Otomatisasi**: Analisa → Download → Potong → Upload
- **Facebook Reels** upload terpisah (sebagai stage tambahan)
- **Real-time progress tracking** dengan progress bar visual
- **Batch processing** untuk multiple video sekaligus
- **Auto-caption** dengan Whisper AI (opsional)
- **Format Shorts** (9:16) otomatis dengan FFmpeg
- **Durasi maksimal 3 menit (180 detik)** untuk setiap klip hasil potongan

### 🌐 **Modern Web Interface**
- **SPA (Single Page Application)** dengan navigasi mulus
- **Dark/Light theme** dengan persistence localStorage
- **Real-time logs** dengan SSE (Server-Sent Events)
- **Glassmorphism design** dengan micro-animations
- **Responsive layout** untuk semua perangkat

### ⚡ **Advanced Features**
- **Scheduler** untuk upload terjadwal (once/daily/weekly)
- **Inline editing** judul & deskripsi momen
- **Video preview** langsung di browser
- **Toast notifications** untuk feedback sistem
- **Auto-refresh** momen setelah analisa selesai
- **Status recovery** setelah server restart
- **Auto-refresh YouTube token** tanpa login ulang
- **Quick Start Script** - `start.bat` untuk menjalankan aplikasi dengan mudah

## 🏗️ Arsitektur Sistem

### Backend Stack
- **FastAPI** - Web framework modern dengan async support
- **SQLite** - Database ringan dengan migrasi otomatis
- **Background Workers** - Thread-based processing queue
- **SSE** - Real-time log streaming
- **Schedule** - Task scheduler untuk upload terjadwal

### Frontend Stack
- **Vanilla JavaScript** - Tanpa framework dependency
- **CSS Variables** - Dynamic theming (dark/light)
- **Glassmorphism** - Modern UI design system
- **Font Awesome** - Icon library
- **Inter & JetBrains Mono** - Typography system

### AI & Processing Stack
- **Google Gemini API** - Content analysis & generation
- **yt-dlp** - YouTube video downloader
- **FFmpeg** - Video processing & editing
- **OpenAI Whisper** - Auto-caption generation
- **YouTube Data API v3** - Video upload & management
- **Facebook Graph API v21.0** - Reels upload (Resumable Upload API)

## 📊 Pipeline Kerja

```
1. INPUT URL → 2. ANALISA AI → 3. DOWNLOAD → 4. POTONG → 5. UPLOAD
```

### 1. **Input & Analisa**
- User memasukkan URL YouTube
- Gemini menganalisa konten, deteksi momen menarik
- Hasil: Judul viral, hashtag, deskripsi, kategori emosi

### 2. **Download & Processing**
- yt-dlp mendownload video master
- Progress tracking real-time (speed, ETA, size)
- Auto-caption dengan Whisper (opsional)

### 3. **Potong & Edit**
- FFmpeg memotong video berdasarkan momen terpilih
- Format conversion ke 9:16 (Shorts)
- Progress tracking per momen

### 4. **Upload & Scheduling**
- Upload otomatis ke YouTube channel
- Upload otomatis ke Facebook Reels (sebagai stage tambahan)
- Metadata optimization (judul, deskripsi, tags)
- Scheduler untuk upload terjadwal

## 🚀 Instalasi & Setup

### Prerequisites
- **Python 3.8+**
- **FFmpeg** (tersedia di PATH)
- **Google Gemini API Key**
- **YouTube OAuth Credentials**

### 1. Clone & Setup Environment
```bash
# Clone repository
git clone <repository-url>
cd aishort

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Update ke Versi Baru
Jika sudah pernah menginstal NurClipper sebelumnya dan ingin update ke versi terbaru:
```bash
# Stop server jika sedang berjalan (Ctrl+C di terminal)

# Update dependencies
pip install -r requirements.txt --upgrade

# Restart server
python web_server.py
```

**Catatan**: Server akan otomatis menjalankan database migration jika ada perubahan schema.
```

### 2. Konfigurasi API Keys
Edit file `environment.txt`:
```txt
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Setup YouTube OAuth
1. Buka [Google Cloud Console](https://console.cloud.google.com/)
2. Buat project baru atau pilih existing project
3. Aktifkan **YouTube Data API v3**
4. Buat **OAuth 2.0 Client ID** (Desktop app)
5. Download `client_secrets.json` dan simpan di root folder

**Cara Kerja Auto-Refresh Token (V2.1.0+):**
- **Login pertama kali**: Buka aplikasi → Klik "Hubungkan YouTube" → Login dengan Google
- **Token disimpan**: Di file `token.pickle` secara otomatis
- **Auto-refresh**: Jika token expired, server otomatis refresh tanpa perlu buka browser
- **Login ulang hanya jika**: Token + refresh token habis (jarang terjadi)

### 4. Setup Facebook Reels (Opsional)
1. Buka [Meta Developer](https://developers.facebook.com/)
2. Buat App baru → pilih type **Business**
3. Tambahkan produk **Graph API**
4. Buka [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
5. Generate token dengan permission: `pages_show_list`, `pages_manage_posts`, `pages_read_engagement`
6. Tukar ke Page Access Token: `GET /me/accounts?access_token={USER_TOKEN}`
7. Copy **Page Access Token** dari response
8. Buka NurClipper → **Settings** → **Facebook Reels** → isi Page ID & Page Access Token

**Catatan**: Facebook hanya perlu Page Access Token (tidak perlu OAuth flow seperti YouTube).

### 5. Jalankan Aplikasi

**Opsi A: Menggunakan Start Script (Recommended)**
```bash
# Klik dua kali file start.bat
# Atau jalankan dari command line:
start.bat
```

**Opsi B: Manual dengan Virtual Environment**
```bash
# Aktifkan virtual environment
venv\Scripts\activate

# Jalankan web server
python web_server.py

# Buka browser dan akses:
# http://localhost:8000

# Untuk stop server, tekan Ctrl+C
```

**Opsi C: Debug Mode (Development)**
```bash
# Jalankan dengan auto-reload (for development)
start_debug.bat

# Ini akan otomatis restart server saat ada perubahan file
```

## 📁 Struktur Project

```
aishort/
├── start.bat                  # Quick start script ( Recommended )
├── start_debug.bat            # Debug start script (with auto-reload)
├── web_server.py              # FastAPI backend server
├── analisa_youtube.py         # Gemini AI analysis module
├── download_youtube.py        # yt-dlp downloader with progress
├── potong_video.py            # FFmpeg video cutter with progress
├── upload_youtube.py          # YouTube uploader with metadata
├── upload_facebook.py         # Facebook Reels uploader (Resumable Upload API)
├── autocaption.py             # Whisper auto-caption module
├── requirements.txt           # Python dependencies
├── environment.txt            # API keys configuration
├── client_secrets.json        # YouTube OAuth credentials
├── token.pickle               # YouTube auth token cache
├── database_konten.db         # SQLite database
├── README.md                  # This documentation
│
├── web_static/                # Frontend assets
│   ├── index.html            # Main HTML SPA
│   ├── style.css           # CSS with dark/light themes
│   └── app.js              # JavaScript application logic
│
├── videos_podcast/          # Downloaded master videos
├── clips_output/           # Processed Shorts clips
└── yt_moments/            # Temporary processing files
```

## 🔧 Konfigurasi

### Environment Variables
File `environment.txt`:
```txt
GEMINI_API_KEY=GEMINI_API_KEY_ANDA
```

### Auto-Caption Settings (Opsional)
Di halaman Settings, konfigurasi:
- **Enable/Disable Auto-Caption**
- **Whisper Model** (tiny, base, small, medium, large)
- **Font Name** untuk subtitle (default: Cooper Black)
- **Font Size** untuk ASS format

### Database Schema
Tabel `moments` memiliki kolom berikut:
| Kolom | Tipe | Keterangan |
|-------|------|------------|
| `id` | INTEGER | Primary key |
| `video_id` | INTEGER | Foreign key ke tabel videos |
| `waktu_start` | TEXT | Waktu awal momen (HH:MM:SS) |
| `waktu_selesai` | TEXT | Waktu akhir momen (HH:MM:SS) |
| `judul_menarik` | TEXT | Judul viral yang dihasilkan Gemini |
| `hashtag_terbaik` | TEXT | Hashtag berlapis untuk SEO |
| `deskripsi_pendek` | TEXT | Deskripsi SEO dengan kategori emosi |
| `is_uploaded` | INTEGER | Status upload YouTube (0=belum, 1=sudah) |
| `is_uploaded_fb` | INTEGER | Status upload Facebook (0=belum, 1=sudah) |
| `is_selected` | INTEGER | Dipilih untuk dipotong (0=tidak, 1=ya) |

**Perubahan di versi 2.1.0**: Tambah kolom `waktu_selesai` untuk durasi potongan akurat.
**Perubahan di versi 2.3.0**: Tambah kolom `is_uploaded_fb` untuk status upload Facebook Reels.

### Theme Customization
- **Dark Theme** (default) - Glassmorphism dengan warna gelap
- **Light Theme** - Tema terang dengan kontras tinggi
- Pilihan disimpan di `localStorage` browser

## 🎮 Cara Penggunaan

### 1. Tambahkan Video
1. Buka aplikasi di `http://localhost:8000`
2. Navigasi ke Dashboard
3. Tempel URL YouTube di textarea
4. Klik "Masukkan ke Antrean"

### 2. Analisa Konten
1. Pilih video dari antrean
2. Klik tombol **🔍 Analisa** di pipeline
3. Tunggu Gemini menganalisa konten (1-2 menit)
4. Lihat hasil: momen menarik, judul viral, hashtag

### 3. Seleksi & Potong
1. Centang momen yang ingin dipotong
2. Klik tombol **✂️ Potong** di pipeline
3. Pantau progress bar real-time
4. Pratinjau klip langsung di browser

### 4. Upload ke YouTube
1. Pastikan sudah login YouTube (tombol "Hubungkan YouTube")
2. Klik tombol **📤 Upload** di pipeline
3. Video akan diupload dengan metadata optimal
4. Atau jadwalkan upload di halaman Schedule

**Catatan Durasi Video (maksimal 3 menit):**
- Durasi klip hasil potongan dibatasi maksimal **3 menit (180 detik)**
- Jika hasil analisa menghasilkan durasi > 3 menit, sistem otomatis memotong ke 3 menit
- Timestamp `waktu_selesai` dari analisa Gemini dipakai sebagai acuan durasi (fallback: `waktu_start` + 180 detik)

### 5. Upload ke Facebook Reels (Opsional)
1. Pastikan sudah mengatur Facebook di Settings (lihat Setup Facebook Reels)
2. Klik tombol **📘 Facebook** di pipeline
3. Semua momen yang sudah dipotong akan diupload ke Facebook Reels
4. Progress upload bisa dipantau di log real-time

### 6. Monitoring & Management
- **Dashboard**: Statistik real-time
- **Antrean**: Kelola semua video
- **Jadwal**: Upload terjadwal
- **Pengaturan**: Konfigurasi sistem

## 🔄 Workflow Otomatis

### All-in-One Mode
Klik tombol **⚡ All-in-One** untuk menjalankan semua tahap sekaligus:
1. Analisa AI → 2. Download → 3. Potong → 4. Upload

### Scheduled Automation
1. Buat jadwal di halaman Schedule
2. Pilih video dan tahap yang dijadwalkan
3. Set tanggal/waktu & pengulangan
4. Sistem akan eksekusi otomatis

## 🛠️ Troubleshooting

### Common Issues

#### 1. "ModuleNotFoundError: No module named 'fastapi'"
```bash
# Pastikan virtual environment aktif
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

#### 2. "FFmpeg not found"
- Download FFmpeg dari [ffmpeg.org](https://ffmpeg.org/)
- Tambahkan ke PATH system
- Atau simpan `ffmpeg.exe` di folder project

#### 3. "YouTube OAuth Error"
- Pastikan `client_secrets.json` ada di root folder
- Hapus `token.pickle` dan coba login ulang
- Verifikasi OAuth consent screen di Google Cloud Console

#### 4. "Gemini API Key Invalid"
- Update `GEMINI_API_KEY` di `environment.txt`
- Pastikan API key aktif di [Google AI Studio](https://makersuite.google.com/)

#### 5. "HTTP Error 403: Forbidden" saat download
- **Penyebab paling umum**: versi yt-dlp sudah lama, URL streaming ditolak CDN YouTube
- Buka **Pengaturan** → kartu Informasi Sistem → klik **Periksa Update** → **Update Sekarang**
- Atau manual: `venv\Scripts\python.exe -m pip install -U yt-dlp`
- Jika masih 403 setelah update: refresh `cookies.txt` (cookies expired juga bisa memicu 403)

### Logs & Debugging
- **Real-time logs** di bagian bawah aplikasi
- **Filter logs** (semua, sukses, error, info)
- **Auto-scroll** untuk monitoring terus-menerus

## 📈 Performance & Optimization

### Database Optimization
- **SQLite dengan indexing** untuk query cepat
- **Automatic migration** untuk schema updates
- **Connection pooling** untuk concurrent access

### Video Processing
- **Parallel processing** untuk multiple moments
- **Progress tracking** real-time
- **Memory optimization** dengan streaming

### Frontend Performance
- **Lazy loading** untuk momen list
- **SSE** untuk real-time updates tanpa polling
- **LocalStorage caching** untuk tema & preferences

## 🔒 Security Considerations

### API Keys Protection
- **Environment variables** untuk sensitive data
- **Never commit** `environment.txt` ke version control
- **Gitignore** untuk credential files

### YouTube OAuth
- **Token caching** di `token.pickle`
- **Auto-refresh** untuk expired tokens
- **Scope minimal** (youtube.upload only)

### Data Privacy
- **Local processing** - video tidak diupload ke server eksternal
- **Temporary files** dihapus setelah processing
- **Database encryption** (opsional)

# 📝 Perubahan & Update Terbaru

## Version 2.4.1 (December 2026)

### 🔧 Perbaikan Bug

#### Bug #1: Download gagal "Requested format is not available"
- **Gejala**: `ERROR: [youtube] <ID>: Requested format is not available. Use --list-formats for a list of available formats` → tahap download exit code 1
- **Penyebab**: `download_youtube.py` memaksa `extractor_args: youtube:player_client=['web','android']`. Client `android` format-nya dilewati YouTube (eksperimen SABR-only) dan client `web` tidak menghasilkan format → yang tersisa hanya storyboard gambar, sehingga selector format (`bestvideo+bestaudio/best`) tidak cocok
- **Solusi**: Hapus pemaksaan `player_client` dan biarkan yt-dlp memilih client default (sudah termasuk fallback multi-client)

#### Bug #2: Download gagal `HTTP Error 403: Forbidden` di tengah transfer
- **Gejala**: Download berjalan sampai beberapa persen lalu `ERROR: unable to download video data: HTTP Error 403: Forbidden`
- **Penyebab**: 403 dari Google bersifat **transient** (URL streaming kedaluwarsa / rate-limit), tapi `retries` di yt-dlp dijalankan tanpa jeda (`retry_sleep_functions` tidak diisi) dan loop app hanya mengulang saat cookies dipakai → satu kali gagal langsung exit
- **Solusi**:
  - `retry_sleep_functions` eksponensial (1s → 30s) untuk `http`, `fragment`, dan `extractor`
  - `retries` 3 → 4, tambah `extractor_retries: 3`
  - Retry tingkat app maksimal **3 percobaan** dengan jeda 10s → 20s; tiap percobaan ekstraksi ulang sehingga mendapat URL streaming baru
  - Error non-transient (format tidak tersedia, dsb.) tetap gagal cepat tanpa jeda

### 📄 File yang Dimodifikasi

| File | Perubahan |
|------|-----------|
| `download_youtube.py` | Hapus `player_client` paksa, `retry_sleep_functions`, loop retry 3x dengan backoff, `KUNCI_ERROR_SEMENTARA` |

### ⚠️ Catatan Penting

1. **Tanpa restart server**: tahap download dijalankan sebagai subprocess, jadi perubahan langsung aktif — cukup klik ulang tahap Download.
2. **Progress bar**: saat retry, progress download kembali ke 0% karena file diunduh ulang (part file lama tetap dipakai untuk resume).
3. **cookies.txt opsional**: video age-restricted tetap butuh `cookies.txt` berisi cookie login YouTube.

## Version 2.4.0 (August 2026)

### 🎯 Fitur Baru

#### Auto-Check & Update yt-dlp
- **Fitur**: Setiap kali aplikasi pertama kali berjalan, server otomatis mengecek versi yt-dlp terbaru dari PyPI
- Jika tersedia versi baru, muncul **modal notifikasi** dengan dua pilihan:
  - **Lanjutkan** — tutup notifikasi dan lanjut pakai aplikasi (tidak muncul lagi selama sesi browser)
  - **Update Sekarang** — update yt-dlp langsung dari aplikasi via pip di background
- **Tombol di Pengaturan**: kartu "Informasi Sistem" kini menampilkan versi yt-dlp aktif, status cek, tombol **Periksa Update**, dan tombol **Update Sekarang** (muncul hanya jika ada versi baru)
- Progres dan hasil update dilaporkan ke **konsol log real-time**
- Versi baru langsung dipakai proses download berikutnya **tanpa restart server** (karena tiap tahap download jalan sebagai subprocess terpisah)

#### Endpoint Baru
| Endpoint | Method | Description |
|---|---|---|
| `/api/ytdlp/status` | GET | Status versi yt-dlp terpasang vs terbaru di PyPI (`?force=true` untuk cek ulang) |
| `/api/ytdlp/update` | POST | Picu update yt-dlp via pip di background thread |

### 🔧 Perbaikan Bug

#### Bug #1: Download gagal dengan HTTP Error 403: Forbidden
- **Gejala**: `ERROR: unable to download video data: HTTP Error 403: Forbidden` saat tahap download
- **Penyebab**: yt-dlp versi lama (2026.3.17, tertinggal ~5 bulan). URL streaming yang dihasilkan ditolak CDN googlevideo YouTube di tengah transfer
- **Solusi**: Update yt-dlp ke `2026.8.19` + pin `requirements.txt` disesuaikan + fitur auto-check agar kejadian serupa cepat terdeteksi

#### Bug #2: Tahap download tercatat "success" padahal gagal
- **Gejala**: Log menampilkan `[Gagal]` tapi exit code 0 → `status_download = success` → pipeline lanjut ke tahap potong tanpa file video utuh
- **Penyebab**: Exception handler di `download_youtube.py` menelan semua error tanpa exit code non-zero
- **Solusi**: Tambah `sys.exit(1)` pada blok except; worker kini benar menandai `failed`, pipeline "all" berhenti di titik yang tepat, dan auto-recovery/reset bekerja sesuai desain

### 📄 File yang Dimodifikasi

| File | Perubahan |
|------|-----------|
| `web_server.py` | Seksi YT-DLP VERSION CHECKER, endpoint status/update, auto-check di startup event |
| `download_youtube.py` | Fix exit code (`sys.exit(1)`) saat download gagal |
| `requirements.txt` | Pin `yt-dlp==2026.8.19` |
| `web_static/index.html` | Modal notifikasi update, seksi yt-dlp di Pengaturan, bump asset v4/v5 |
| `web_static/app.js` | Logika fetchYtdlpStatus/render/polling, handler modal & tombol update |
| `web_static/style.css` | Style `.ci-update`, `.ytdlp-update-box`, `.ytdlp-update-actions` |

### ⚠️ Catatan Penting

1. **Restart server** diperlukan setelah update kode ini agar endpoint baru aktif.
2. **Hard refresh browser** (`Ctrl+F5`) untuk memuat asset terbaru (cache-buster sudah dinaikkan).
3. Jika error 403 muncul lagi beberapa bulan ke depan, buka **Pengaturan** → klik **Periksa Update** → **Update Sekarang**.

## Version 2.2.0 (June 2026)

### 🎯 Fitur Baru

#### Pipeline Auto-Recovery
- **Fitur**: Jika pipeline "All-in-One" gagal di tengah jalan, status tahap yang tersisa otomatis direset ke `pending` bukan stuck di `processing`
- **Implementasi**:
  - `web_server.py`: Background worker reset `status_download`, `status_potong`, `status_upload` yang masih `processing` saat tahap analisa gagal
  - Worker loop dibungkus try/except agar error crash tidak meninggalkan status menggantung

#### Reset Status API
- **Fitur**: Endpoint baru `/api/reset/{video_id}` untuk reset manual status video yang stuck
- **Implementasi**:
  - Semua status tahap dikembalikan ke `pending`, `error_message` dihapus
  - Tombol "Reset" baru di pipeline header (samping All-in-One)

#### Periodic Stale Cleanup
- **Fitur**: Background thread otomatis memeriksa dan mereset status `processing` yang macet setiap 5 menit
- **Implementasi**: `web_server.py` — thread daemon `stale_status_cleanup()` berjalan startup

#### Better Error Handling Upload
- **Fitur**: Error upload YouTube sekarang menampilkan HTTP status code dan detail dari Google API
- **Implementasi**:
  - `HttpError` khusus: tampilkan status code & pesan error asli
  - Deteksi otomatis: 403 (quota), 401 (auth expired)
  - Fallback: traceback untuk error tidak dikenal

### 🔧 Perbaikan Bug

#### Bug #1: Pipeline "all" stuck di "processing" setelah gagal
- **Gejala**: Tombol stage tetap disabled karena status `processing` tidak pernah direset
- **Penyebab**: `trigger_stage()` set semua 4 status ke `processing`, tapi worker hanya update 1 yang gagal
- **Solusi**: Worker sekarang mereset sisa stage ke `pending` saat pipeline gagal

#### Bug #2: Error upload dengan pesan kosong
- **Gejala**: `[Gagal] Terjadi error saat upload video ini: ` (pesan kosong)
- **Penyebab**: `str(e)` mengembalikan string kosong untuk `HttpError` tertentu
- **Solusi**: Tangkap `HttpError` secara spesifik, parse response body untuk detail

#### Bug #3: Worker crash meninggalkan status menggantung
- **Gejala**: Worker error fatal menyebabkan status "processing" selamanya
- **Penyebab**: Tidak ada try/except di inner loop worker
- **Solusi**: Inner task dibungkus try/except dengan reset status di `finally`

### 📄 File yang Dimodifikasi

| File | Perubahan |
|------|-----------|
| `web_server.py` | Reset remaining stages, inner try/except, `/api/reset/{video_id}`, periodic stale cleanup |
| `upload_youtube.py` | Error handling overhaul: HttpError, status code, traceback, deteksi quota & auth |
| `web_static/index.html` | Tombol "Reset" di pipeline header |
| `web_static/style.css` | Style `.btn-warning-ghost`, `.pipeline-actions` |
| `web_static/app.js` | Reset button handler, auto-refresh UI on failure/success logs |

### ⚠️ Catatan Penting

1. **Auto-Recovery Pipeline**: Pipeline All-in-One yang gagal sekarang otomatis mereset stage tersisa. Tidak perlu restart server.
2. **Manual Reset**: Jika ada status yang tetap `processing` karena alasan lain, gunakan tombol **Reset** di panel detail video.
3. **Periodic Cleanup**: Setiap 5 menit, server otomatis membersihkan status `processing` yang macet.
4. **Error Upload Detail**: Error upload sekarang menampilkan HTTP status (403=quota, 401=auth) untuk diagnosis cepat.

## Version 2.1.0 (June 2026)

### 🎯 Fitur Baru

#### Durasi Video Maksimal 59 Detik
- **Fitur**: Semua potongan video otomatis dibatasi maksimal 59 detik
- **Implementasi**: 
  - `potong_video.py`: Hitung durasi dari `waktu_start` & `waktu_selesai`, batas maksimal 59 detik
  - `analisa_youtube.py`: Gemini prompt sudah menyebutkan durasi 30-59 detik
  - Log info saat durasi dibatasi

#### Auto-Refresh Token YouTube
- **Fitur**: Login YouTube hanya pertama kali, token otomatis di-refresh saat expired
- **Implementasi**:
  - Token disimpan di `token.pickle`
  - Jika token expired tapi ada `refresh_token`, otomatis refresh tanpa browser
  - User hanya perlu login manual jika tidak ada refresh token

#### Database Schema Update
- **Fitur**: Tambah kolom `waktu_selesai` ke tabel `moments`
- **Implementasi**:
  - `web_server.py`: Migration otomatis menambah kolom `waktu_selesai`
  - `analisa_youtube.py`: Simpan `waktu_selesai` = `waktu_start` + 59 detik
  - `potong_video.py`: Gunakan `waktu_selesai` untuk hitung durasi actual

#### Encoding Fix untuk Windows
- **Fitur**: Handle Unicode/Emoji characters di output console Windows
- **Implementasi**:
  - `upload_youtube.py`: `safe_print()` dengan UTF-8 encoding
  - `analisa_youtube.py`: UTF-8 encoding fix
  - `potong_video.py`: UTF-8 encoding fix
  - Semua `print()` diganti dengan `safe_print()`

### 🔧 Perbaikan Bug

#### Bug #1: Upload Gagal karena Unicode Error
- **Gejala**: `UnicodeEncodeError: 'charmap' codec can't encode character '\U0001f631'`
- **Penyebab**: Windows menggunakan encoding cp1252 yang tidak support Unicode emoji
- **Solusi**: Tambah encoding fix dan `safe_print()` di semua modul YouTube

#### Bug #2: Durasi Potongan Tidak Sesuai
- **Gejala**: Potongan video selalu 59 detik meskipun Gemini memberikan waktu selesai berbeda
- **Penyebab**: Hardcoded durasi `-t 59` di FFmpeg command
- **Solusi**: Hitung durasi dari `waktu_start` & `waktu_selesai`, max 59 detik

### 📄 File yang Dimodifikasi

| File | Perubahan |
|------|-----------|
| `web_server.py` | Migration database: tambah kolom `waktu_selesai` |
| `analisa_youtube.py` | Tambah fungsi `hitung_waktu_selesai()`, simpan `waktu_selesai` ke DB |
| `potong_video.py` | Tambah encoding fix, gunakan `waktu_selesai`, durasi max 59 detik |

### 📄 File Baru

| File | Keterangan |
|------|-----------|
| `start.bat` | Script batch untuk menjalankan aplikasi dengan virtual environment |
| `start_debug.bat` | Script batch untuk development dengan auto-reload |
| `upload_youtube.py` | Tambah encoding fix, auto-refresh token, `safe_print()` |

### 📊 Cara Menggunakan Fitur Baru

#### Durasi Video Maksimal 59 Detik
1. Jalankan analisa → Gemini akan menghasilkan `waktu_start` & `waktu_selesai`
2. Jalankan potong → Durasi akan dibatasi maksimal 59 detik
3. Jika durasi > 59 detik, akan ada log: `[Info] Durasi (X detik) terlalu panjang, memotong ke 59 detik...`

#### Auto-Refresh Token YouTube
1. **Login pertama kali**: Klik "Hubungkan YouTube" → login dengan Google
2. **Upload selanjutnya**: Server otomatis refresh token jika expired
3. **Login tidak perlu** lagi kecuali token + refresh token habis

### ⚠️ Catatan Penting

1. **Durasi klip**: Batas potongan saat ini adalah 3 menit (180 detik). YouTube hanya menganggap video ≤ 60 detik sebagai Shorts; klip lebih panjang diunggah sebagai video biasa.
2. **Token YouTube**: Jika login ulang diperlukan, hapus `token.pickle` lalu login lagi.
3. **Database Migration**: Server otomatis menambah kolom `waktu_selesai` saat startup.
4. **Encoding Windows**: Jika ada error encoding, pastikan Python versi 3.7+ digunakan.

---

## 🚀 Deployment

### Local Development
```bash
python web_server.py
# Access: http://localhost:8000
```

### Production Deployment
1. **Use production server** (uvicorn dengan workers)
2. **Environment variables** untuk API keys
3. **Reverse proxy** (nginx/Apache)
4. **SSL certificate** untuk HTTPS
5. **Database backup** routine

### Docker (Coming Soon)
```dockerfile
# Dockerfile example
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "web_server.py"]
```

## 📚 API Documentation

### Endpoints Utama

#### Video Management
- `GET /api/videos` - List semua video
- `POST /api/videos` - Tambah video baru
- `DELETE /api/videos/{id}` - Hapus video

#### Processing Pipeline
- `POST /api/process/{video_id}/{stage}` - Trigger stage processing
- `GET /api/moments/{video_id}` - Get momen untuk video

#### Real-time Features
- `GET /api/logs/stream` - SSE log streaming
- `GET /api/config` - Get system configuration
- `POST /api/config` - Update configuration

#### YouTube Integration
- `POST /api/youtube-auth` - Initiate OAuth flow
- `GET /api/youtube-status` - Check auth status

#### yt-dlp Maintenance (v2.4.0)
- `GET /api/ytdlp/status` - Status versi yt-dlp terpasang vs terbaru di PyPI (`?force=true` untuk cek ulang)
- `POST /api/ytdlp/update` - Update yt-dlp via pip di background thread

## 🤝 Contributing

### Development Setup
1. Fork repository
2. Create feature branch
3. Install dev dependencies
4. Make changes with tests
5. Submit pull request

### Code Style
- **Black** untuk Python formatting
- **ESLint** untuk JavaScript (planned)
- **PEP 8** compliance untuk Python code

### Testing
- **Unit tests** untuk core modules
- **Integration tests** untuk API endpoints
- **E2E tests** untuk user workflows

## 📄 License

MIT License - lihat [LICENSE](LICENSE) file untuk detail.

## 🙏 Credits

- **Google Gemini AI** untuk content analysis
- **FastAPI** untuk web framework
- **FFmpeg** untuk video processing
- **yt-dlp** untuk YouTube downloading
- **OpenAI Whisper** untuk auto-caption
- **Font Awesome** untuk icon system

## 📞 Support & Contact

- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Documentation**: [Wiki](https://github.com/your-repo/wiki)
- **Email**: support@example.com

---

**NurClipper** - Automate Your YouTube Shorts Creation 🚀

*Terakhir diperbarui: December 2026*
*Version: 2.4.1*