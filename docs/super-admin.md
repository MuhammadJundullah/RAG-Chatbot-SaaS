# Super Admin

Super admin mengelola perusahaan dan konfigurasi platform lintas tenant. Endpoint di bagian ini memerlukan token Bearer dengan role `super_admin`. Semua path berikut memiliki prefix `/api`.

## Perusahaan dan admin

| Method | Path | Fungsi |
|---|---|---|
| GET | `/admin/companies` | Daftar perusahaan dengan pagination/filter. |
| POST | `/admin/companies` | Membuat perusahaan. |
| GET | `/admin/companies/{company_id}` | Detail perusahaan. |
| PUT | `/admin/companies/{company_id}` | Memperbarui data perusahaan. |
| PATCH | `/admin/companies/{company_id}/status` | Mengubah status perusahaan, termasuk aktivasi/persetujuan. |
| DELETE | `/admin/companies/{company_id}` | Menghapus perusahaan. |
| PUT | `/admin/companies/admins/{user_id}` | Memperbarui admin perusahaan. |
| PUT | `/admin/superadmin/me` | Memperbarui profil super admin. |

## Subscription, paket, dan operasional

| Method | Path | Fungsi |
|---|---|---|
| GET | `/admin/subscriptions` | Daftar subscription. |
| POST | `/admin/subscriptions/{subscription_id}/activate-manual` | Aktivasi subscription secara manual. |
| POST | `/admin/companies/{company_id}/add-topup` | Menambahkan top-up ke perusahaan. |
| POST | `/admin/plans` | Membuat plan. |
| GET | `/admin/plan` | Daftar plan. |
| PUT | `/admin/plans/{plan_id}` | Memperbarui plan. |
| DELETE | `/admin/plans/{plan_id}` | Menghapus plan. |
| GET | `/admin/plans-pricing` | Melihat harga plan dan paket top-up. |
| PATCH | `/admin/plans-pricing` | Memperbarui harga plan dan paket top-up. |
| GET | `/admin/activity-logs` | Melihat activity log dengan filter/pagination. |
| GET | `/admin/activity-logs/type` | Melihat kategori activity log; dapat difilter dengan `company_id`. |
| GET | `/admin/export-logs` | Mengekspor log. |
| GET | `/admin/transactions` | Daftar transaksi lintas perusahaan dengan filter/pagination. |
| GET | `/admin/chatlogs/` | Melihat chatlog lintas perusahaan. |
| GET | `/admin/chatlogs/export` | Mengekspor chatlog lintas perusahaan. |
| GET | `/dashboard/admin/summary` | Ringkasan dashboard super admin. |

Untuk parameter, skema request/response, dan endpoint admin lain, lihat OpenAPI di `/docs`.
