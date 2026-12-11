# Authentication

Endpoint autentikasi berlaku untuk company admin, employee, dan super admin. Kirim token hasil login pada endpoint terlindungi dengan header `Authorization: Bearer <access_token>`.

| Method | Path | Fungsi |
|---|---|---|
| POST | `/api/auth/register` | Registrasi perusahaan dan admin pertama. Perusahaan menunggu persetujuan super admin. Employee tidak dapat mendaftar sendiri. |
| POST | `/api/auth/user/token` | Login menggunakan email atau username dan password; menghasilkan access token dan data user. |
| GET | `/api/auth/me` | Mengambil profil user dari token aktif. |
| POST | `/api/auth/request-password-reset?email=...` | Meminta instruksi reset password untuk email. |
| POST | `/api/auth/reset-password` | Reset password dengan email, token reset, dan password baru. |

Contoh login:

```json
{
  "email": "admin@perusahaan.id",
  "password": "password"
}
```

`email` atau `username` digunakan untuk identifikasi login. Bentuk payload reset password mengikuti skema `PasswordResetRequest` di OpenAPI (`/docs`).
