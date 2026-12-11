# Company Admin

Company admin hanya dapat mengakses data perusahaan yang menaunginya. Akun dapat menggunakan endpoint admin perusahaan setelah perusahaan aktif/disetujui. Semua path berikut memiliki prefix `/api`.

## Perusahaan dan karyawan

| Method | Path | Fungsi |
|---|---|---|
| GET | `/companies/me` | Detail perusahaan admin yang sedang login. |
| PUT | `/companies/me` | Memperbarui informasi perusahaan. |
| GET | `/companies/users` | Daftar karyawan perusahaan dengan pagination dan pencarian (`page`, `limit`, `search`). |
| POST | `/companies/employees/register` | Membuat akun employee. |
| PUT | `/companies/employees/{employee_id}` | Memperbarui data employee. |
| PATCH | `/companies/employees/{employee_id}/status` | Mengubah status employee. |
| DELETE | `/companies/employees/{employee_id}` | Menghapus employee. |

## Dokumen dan basis pengetahuan

| Method | Path | Fungsi |
|---|---|---|
| POST | `/documents/upload` | Upload dokumen (multipart: `file`, `name`, opsional `tags`). |
| GET | `/documents/` | Daftar dokumen dengan `page` dan `limit`. |
| GET | `/documents/pending-validation` | Daftar hasil ekstraksi yang menunggu pemeriksaan. |
| GET | `/documents/{document_id}` | Detail dokumen. |
| POST | `/documents/{document_id}/confirm` | Konfirmasi `confirmed_text` dan mulai embedding. |
| PUT | `/documents/{document_id}/content` | Memperbarui teks, judul, atau tag dokumen. |
| PUT | `/documents/{document_id}/retry` | Mengulang upload yang gagal. |
| POST | `/documents/{document_id}/retry-processing` | Mengulang pemrosesan dokumen yang gagal. |
| DELETE | `/documents/{document_id}` | Menghapus dokumen. |

Pemrosesan dokumen berjalan asinkron. Periksa status dokumen melalui daftar/detail sebelum mengandalkannya dalam jawaban chat.

## Chat, pemantauan, dan paket

| Method | Path | Fungsi |
|---|---|---|
| GET | `/dashboard/summary` | Ringkasan dashboard perusahaan. |
| GET | `/company/chatlogs/` | Riwayat chat perusahaan dengan filter dan pagination. |
| GET | `/company/chatlogs/export` | Ekspor riwayat chat perusahaan. |
| GET | `/company/chatlogs/{conversation_id}` | Detail percakapan employee di perusahaan ini. |
| DELETE | `/company/chatlogs/{chatlog_id}` | Menghapus entri chatlog dalam cakupan perusahaan. |
| GET | `/subscriptions/my-status` | Status paket/subscription perusahaan. |
| GET | `/plans` | Paket yang tersedia beserta subscription. |
| POST | `/subscriptions/create-payment` | Memulai pembayaran subscription/upgrade. |
| POST | `/subscriptions/top-up` | Memulai pembelian top-up. |
| GET | `/subscriptions/transactions` | Riwayat transaksi perusahaan dengan pagination. |
| GET | `/subscriptions/transactions/{transaction_id}/receipt` | Receipt pembayaran berdasarkan ID transaksi. |
| GET | `/subscriptions/transactions/receipt?trx_id=...` | Receipt berdasarkan referensi transaksi atau ID. |
| GET | `/subscriptions/transactions/payment-success?trx_id=...` | Ringkasan status transaksi setelah pembayaran. |

Endpoint transaksi memerlukan autentikasi sesuai dependency masing-masing. Bentuk body, filter, dan respons terperinci tersedia di `/docs`.
