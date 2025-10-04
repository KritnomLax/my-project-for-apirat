รักเธอคนนี้ 24Hour — Development README

This README explains how to run the Django development server, manage the Python virtual environment, and build the Tailwind CSS assets used by the project.

Prerequisites
- Python 3.11+ (a Python 3.13 interpreter is used in development here)
- Node.js + npm (for Tailwind build)
- A virtual environment for Python (recommended)

Windows PowerShell quick start

# 1) Create and activate a venv (if you haven't already)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install Python dependencies
pip install -r requirements.txt

# 3) Build Tailwind CSS (one-time or after changes to static_src)
cd red\static_src
npm install
npm run build:css
cd ..\..\

# 4) Apply migrations and run the development server
python manage.py migrate
python manage.py runserver

Notes
- Static CSS build output is placed in `red/static/styles.css` and consumed by templates.
- Uploaded media files are stored in the `media/` directory defined in settings.
- If you add or modify models, run `python manage.py makemigrations` and `python manage.py migrate`.

If you prefer POSIX shell commands adapt the above accordingly.

Frontend developer notes
-----------------------
- Tailwind source is under `red/static_src/`.
- To rebuild styles locally:
	1. cd red/static_src
	2. npm install
	# รักเธอคนนี้ 24Hour — README (สำหรับนักพัฒนา)

	สรุปสั้น ๆ
	โปรเจคนี้เป็นเว็บแอป Django สำหรับจัดการห้องและการจอง (Back-end + simple Tailwind frontend).

	ข้อกำหนดเบื้องต้น
	- Python 3.11+ (โปรเจคพัฒนาและทดสอบบน Python 3.13)
	- Node.js + npm (ใช้สำหรับ build Tailwind CSS)
	- Git (ถ้าต้องการ push ขึ้น GitHub)

	โครงสร้างสำคัญ
	- แอป Django: `booking/`
	- ไฟล์ตั้งค่า: `config/settings.py`
	- Tailwind source: `red/static_src/` (output -> `red/static/styles.css`)
	- Media (uploads): `media/`

	การตั้งค่าและรัน (Windows PowerShell)
	1) สร้างและเปิด virtual environment
	```powershell
	python -m venv .venv
	. .\.venv\Scripts\Activate.ps1
	```

	2) ติดตั้ง Python dependencies
	```powershell
	python -m pip install -r requirements.txt
	```

	3) (Frontend) ติดตั้ง Node deps และ build Tailwind
	```powershell
	cd red\static_src
	npm install
	npm run build:css
	cd ..\..
	```

	4) Database migration และรันเซิร์ฟเวอร์
	```powershell
	python manage.py migrate
	python manage.py createsuperuser   # สร้างบัญชีผู้ดูแล (optional)
	python manage.py runserver
	```

	5) ทดลองใช้งาน
	- เปิดเบราว์เซอร์ที่ http://127.0.0.1:8000/ เพื่อดูหน้าเว็บ

	การรันเทสต์ (ที่ผมเพิ่มไว้สำหรับ backend)
	```powershell
	. .\.venv\Scripts\Activate.ps1
	python manage.py test booking
	```

	การเตรียมส่งขึ้น GitHub (สั้น ๆ)
	1) สร้าง repo บน GitHub (เว็บ)
	2) จาก project root รัน:
	```powershell
	git init
	git add .
	git commit -m "Initial snapshot: backend + tailwind scaffold"
	git remote add origin <YOUR_GITHUB_URL>
	git branch -M main
	git push -u origin main
	```

	ข้อควรระวังเรื่องความลับ
	- อย่าเก็บค่า SECRET_KEY ที่แท้จริง, คีย์ OAuth หรือไฟล์ `.env` ใน repo สาธารณะ
	- `db.sqlite3`, โฟลเดอร์ `media/` และ `red/static/styles.css` ถูก .gitignore ไว้แล้ว (styles.css สามารถ rebuild ได้)

	วิธีที่แนะนำให้ทีม Frontend ทำงานร่วมกัน
	- Frontend devs: clone repo แล้วรัน `npm install` ใน `red/static_src` แล้ว `npm run build:css` เพื่ออัปเดต `red/static/styles.css` ที่คอมไพล์แล้ว
	- ถ้าต้องการแยก frontend เป็น repo แยก: ให้คัดลอกเฉพาะไฟล์ CSS ที่คอมไพล์แล้วหรือส่ง workflow build แยกตามต้องการ

	สคริปต์ช่วยทดสอบ (มีอยู่ใน repo)
	- `scripts/walkthrough.py` — สคริปต์ Python สำหรับรัน walkthrough แบบอัตโนมัติ (สร้าง room + booking, upload image, remove image)
	  - รันโดยใช้ venv: `.\.venv\Scripts\python.exe scripts\walkthrough.py`

	คำแนะนำการ deploy (สั้น ๆ)
	- ตั้ง `DEBUG = False` ใน `config/settings.py` (หรือใช้ env var)
	- ตั้งค่า `ALLOWED_HOSTS` ให้ถูกต้อง
	- เก็บ `SECRET_KEY` เป็นตัวแปรแวดล้อม (env var) หรือใช้ secret manager
	- เก็บ static files ด้วย `collectstatic` และใช้เว็บเซิร์ฟเวอร์ (nginx) หรือ CDN ใน production
	- ใช้ WSGI/ASGI server เช่น gunicorn/uvicorn พร้อม reverse proxy

	ต้องการให้ผมช่วยอะไรต่อ?
	- ผมช่วยสร้าง `CONTRIBUTING.md` หรือ `dev-setup.md` แบบละเอียดให้ทีม frontend ได้ (บอกผมได้เลย)
	- ผมสามารถรัน `git init` + push ขึ้น remote ให้ถ้าคุณส่ง URL ของ repo และอนุญาตให้ผมรันคำสั่ง

	---
	ขอให้สนุกกับการพัฒนา ถ้าต้องการให้ผมเพิ่มตัวอย่าง API docs หรือ Postman collection ให้ทีม frontend บอกมาได้เลย
