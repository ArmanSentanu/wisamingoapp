PANDUAN HOSTING WISAMIGO DI PYTHONANYWHERE TANPA GITHUB

Username PythonAnywhere pada contoh ini: Wisamingo
Domain: https://Wisamingo.pythonanywhere.com

1. Upload ZIP ini ke PythonAnywhere
   Menu: Files
   Upload file wisamingo.zip ke /home/Wisamingo/

2. Buka Bash Console
   Menu: Consoles > Bash

3. Jalankan perintah ini satu per satu:

   cd ~
   rm -rf wisamingo
   unzip wisamingo.zip
   cd wisamingo

   python3.13 -m venv venv
   source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt

   python manage.py migrate
   python manage.py collectstatic --noinput

4. Setting menu Web PythonAnywhere

   Source code:
   /home/Wisamingo/wisamingo

   Working directory:
   /home/Wisamingo/wisamingo

   Virtualenv:
   /home/Wisamingo/wisamingo/venv

5. Edit WSGI configuration file

   Hapus semua isi file WSGI, lalu isi dengan isi file:
   pythonanywhere_wsgi.py

6. Static files

   URL:
   /static/

   Directory:
   /home/Wisamingo/wisamingo/staticfiles

   Kalau ingin upload foto/avatar/media:
   URL:
   /media/

   Directory:
   /home/Wisamingo/wisamingo/media

7. Klik Reload

   Klik tombol hijau:
   Reload Wisamingo.pythonanywhere.com

8. Buka web

   https://Wisamingo.pythonanywhere.com

Kalau error:
- Buka Web > Error log
- Screenshot bagian error terbaru
- Kirim ke ChatGPT untuk dicek
