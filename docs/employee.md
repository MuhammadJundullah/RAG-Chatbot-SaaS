# Employee

Employee menggunakan token Bearer dari endpoint login. Akses dibatasi ke fitur employee dan data perusahaan yang terkait dengan akunnya. Semua path berikut memiliki prefix `/api`.

| Method | Path | Fungsi |
|---|---|---|
| GET | `/companies/` | Melihat informasi perusahaan sendiri. |
| POST | `/chat` | Mengirim pesan ke chatbot RAG. Terima `message` dan opsional `conversation_id`. |
| POST | `/sse/chat` | Mengirim pesan dan menerima respons streaming melalui Server-Sent Events. |
| GET | `/conversations` | Daftar percakapan chat. |
| PATCH | `/chat/conversations/{conversation_id}/archive` | Mengarsipkan percakapan. |
| PATCH | `/chat/conversations/{conversation_id}/archive-status` | Mengubah status arsip percakapan. |
| PATCH | `/chat/conversations/{conversation_id}/title` | Mengubah judul percakapan. |
| GET | `/chat/document` | Melihat dokumen yang relevan/tersedia untuk fitur chat. |
| GET | `/chatlogs/` | Riwayat chat milik user saat ini; mendukung pagination/filter. |
| GET | `/chatlogs/conversations` | Daftar percakapan dan pencarian. |
| GET | `/chatlogs/{conversation_id}` | Riwayat dalam satu percakapan milik user. |
| DELETE | `/chatlogs/{conversation_id}` | Menghapus percakapan milik user. |
| GET | `/chatlogs/recommendations/topics` | Rekomendasi topik berdasarkan divisi. |

Ketersediaan chat dapat bergantung pada subscription dan kuota perusahaan. Detail payload serta format streaming dapat dilihat di OpenAPI `/docs`.
