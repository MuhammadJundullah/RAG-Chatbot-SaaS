# Root & Health Check

Endpoint dasar untuk memeriksa API dan ketersediaan layanan.

| Method | Path | Auth | Fungsi |
|---|---|---|---|
| GET | `/api/` | Tidak | Mengembalikan pesan bahwa API berjalan. |
| GET | `/api/health` | Tidak | Mengembalikan status `healthy`; dependency database tetap diminta oleh endpoint. |

Dokumentasi interaktif FastAPI tersedia di `/docs`, dan skema OpenAPI di `/openapi.json`.
