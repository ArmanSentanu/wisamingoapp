# 🚂 Deploy Wisamigo ke Railway

## Langkah-langkah Deploy

### 1. Buat Akun Railway
Daftar di [railway.app](https://railway.app) (gratis, pakai GitHub).

### 2. Upload / Push Proyek ke GitHub
Unzip file ini, lalu push ke repo GitHub baru:
```bash
git init
git add .
git commit -m "initial commit"
git remote add origin https://github.com/USERNAME/wisamigo.git
git push -u origin main
```

### 3. Buat Proyek di Railway
1. Login ke railway.app → **New Project**
2. Pilih **Deploy from GitHub repo** → pilih repo wisamigo
3. Railway akan otomatis detect Django dan mulai build

### 4. Tambahkan MySQL Database
1. Di dashboard proyek Railway → klik **+ Add Service**
2. Pilih **Database → MySQL**
3. Railway akan otomatis membuat variabel: `MYSQLHOST`, `MYSQLPORT`, `MYSQLUSER`, `MYSQLPASSWORD`, `MYSQLDB`

### 5. Set Environment Variables
Di tab **Variables** project Railway, tambahkan:

| Key | Value |
|-----|-------|
| `SECRET_KEY` | (generate string acak panjang) |
| `DEBUG` | `False` |
| `GEMINI_API_KEY` | API key Gemini kamu |

> Variabel MySQL sudah otomatis terisi dari plugin MySQL Railway.

### 6. Import Database
Setelah MySQL berjalan, import `wisamigo_db.sql`:

**Cara A — Railway CLI:**
```bash
railway login
railway link  # pilih project kamu
railway run mysql -h $MYSQLHOST -u $MYSQLUSER -p$MYSQLPASSWORD $MYSQLDB < wisamigo_db.sql
```

**Cara B — TablePlus / DBeaver:**
1. Buka tab MySQL di Railway → klik **Connect** → copy credentials
2. Buka TablePlus → New Connection → MySQL → paste credentials
3. Import file `wisamigo_db.sql`

### 7. Deploy Otomatis
Setiap push ke GitHub akan otomatis di-redeploy.  
Railway akan menjalankan:
```
python manage.py migrate
python manage.py collectstatic
gunicorn wisamigo_project.wsgi ...
```

### 8. Buka Aplikasi
Klik domain `.up.railway.app` yang muncul di dashboard → aplikasi jalan! 🎉

---

## Struktur Env Variables Railway MySQL

Railway MySQL plugin menyediakan variabel dengan nama:
- `MYSQLHOST` → hostname internal
- `MYSQLPORT` → port (biasanya 3306)
- `MYSQLUSER` → username
- `MYSQLPASSWORD` → password
- `MYSQLDB` → nama database

Settings.py sudah dikonfigurasi untuk membaca variabel ini secara otomatis.

---

## Troubleshooting

| Masalah | Solusi |
|--------|--------|
| Build gagal (mysqlclient) | Railway pakai nixpacks, sudah include libmysqlclient |
| Static files tidak muncul | `collectstatic` jalan otomatis via railway.toml |
| Database belum terhubung | Pastikan plugin MySQL sudah di-add ke project |
| Error CSRF | Domain sudah otomatis diizinkan via `ALLOWED_HOSTS = ['*']` |
