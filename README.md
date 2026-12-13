# SmartAI API

Backend API multi-tenant untuk chatbot perusahaan berbasis Retrieval-Augmented Generation (RAG). Admin perusahaan mengelola karyawan dan dokumen; karyawan bertanya melalui chat berdasarkan dokumen perusahaan. Super admin mengelola perusahaan dan layanan platform.

## Teknologi

FastAPI, PostgreSQL, SQLAlchemy async, Celery/Redis, Pinecone, Together AI, dan penyimpanan dokumen S3-compatible.

## Menjalankan secara lokal

1. Siapkan Python sesuai dependensi di `requirements.txt` dan layanan PostgreSQL, Redis, serta kredensial penyedia yang diperlukan.
2. Salin `.env.example` menjadi `.env`, lalu isi konfigurasi lokal. Jangan commit rahasia.
3. Pasang dependensi: `pip install -r requirements.txt`.
4. Jalankan migrasi: `alembic upgrade head`.
5. Jalankan API: `uvicorn app.main:app --reload` (default `http://localhost:8000`). Untuk worker Celery: `celery -A app.core.celery_app worker --loglevel=info`.

Dokumentasi OpenAPI tersedia di `/docs` saat server berjalan. Endpoint API menggunakan prefix `/api`.

## Dokumentasi per role

- [Root & Health Check](docs/root-health-check.md)
- [Authentication](docs/authentication.md)
- [Company Admin](docs/company-admin.md)
- [Employee](docs/employee.md)
- [Super Admin](docs/super-admin.md)

update