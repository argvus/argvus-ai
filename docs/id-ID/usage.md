---
title: Penggunaan dan pemecahan masalah
description: Pilih agen, kontrol ikon taskbar dan diagnosa integrasi yang hilang.
---

## Buka agen

Tekan **SUPER + A**, klik robot taskbar, atau pilih entri agen di peluncur aplikasi. Jika tersedia, ARGVUS Ferret tercantum sebelum agen pemrograman. Ferret berasal dari paket `argvus-ferret`, yang memiliki entri desktopnya. Claude Code dapat dipasang saat penggunaan pertama melalui pemasang resmi Anthropic jika `curl` dan `bash` tersedia; **Esc** membatalkan pemilih tanpa menjalankan atau mengunduh apa pun. Pemilih menampilkan executable OpenCode dan Codex yang tersedia. Pemilih menampilkan executable OpenCode dan Codex yang tersedia.

Terminal mewarisi direktori kerja pemanggil; peluncuran grafis biasanya dimulai dari direktori home sesi. Mulai agen dari terminal proyek ketika Anda membutuhkan direktori kerja tertentu.

Saat Ferret dipilih di pemilih GTK, aplikasi terbuka di bingkai Kitty mengambang yang sama dan berada di tengah seperti agen lainnya (1399 × 920). Sembilan entri desktop agen memakai ikon merek yang sama dengan yang ditampilkan di pemilih.

## Visibilitas taskbar

Buka **Control Center > Appearance > Taskbar > Icons > Optional modules**, aktifkan **AI Agents**, lalu klik **Apply**. Robot tersebut milik `group/right-2`; jika lacinya tersembunyi, perluas grup utilitas. Preferensi adalah `/taskbar/icons/ai_agents_enabled`, default true, dan bertahan saat regenerasi. Ini hanya mengontrol ikon: pintasan dan entri desktop tetap tersedia. Ketersediaan saat runtime masih bisa menyembunyikan ikon yang diaktifkan.

## Perintah diagnostik

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```

`list` hanya melaporkan agen yang terpasang. `status` menghasilkan JSON Taskbar, sementara `status --check` melaporkan apakah ada pilihan menu yang terpasang atau dapat dipasang melalui status keluarannya. Hanya memilih/meluncurkan Claude yang dapat memulai pemasangannya; `run-claude` adalah titik masuk terminal internal.

Jika pintasan masih menggunakan kombinasi lama, periksa pengaturan pribadi di halaman pintasan keyboard di Control Center; default yang dikemas tidak menimpanya. Jika robot menghilang setelah menerapkan pengaturan tampilan, perbarui `argvus-appearance` dan buat ulang/terapkan pengaturan taskbar. Hindari mengedit file Taskbar/Lua yang dihasilkan secara langsung.

Jika pemasangan Claude gagal, periksa pesan kesalahan terminal dan koneksi jaringan, lalu pilih Claude lagi. Pemasang resmi berjalan sebagai pengguna Anda dan menempatkan `claude` di `~/.local/bin/claude`; peluncur menambahkan direktori itu ke PATH proses yang dijalankan tanpa mengubah berkas startup shell. OpenCode dan Codex ditemukan melalui PATH sesi grafis, tanpa alias shell atau skrip startup interaktif.

Kembali ke [AI Agents](/docs/argvus-ai/).

Agen terbuka di jendela Kitty mengambang di tengah berjudul `ARGVUS AI Agent`, dengan header dan footer ARGVUS. Tekan **Ctrl + E** untuk menutup jendela agen. Pintasan ini dicadangkan oleh frame; Esc dan Ctrl+C tetap tersedia untuk agen.Profil Kitty khusus `ai-agents` menyembunyikan tab dan menghapus shortcut yang diwarisi untuk tab, split, dan layar penuh. Shortcut clipboard Ctrl+Shift+C dan Ctrl+Shift+V tetap tersedia. Konfigurasi yang dihasilkan adalah `kitty-tui/kitty-ai-agents.conf` di bawah direktori cache ARGVUS. Modul paket Hyprland memfloat dan memusatkan jendela dengan kelas `argvus-ai` pada 1399 × 920.

## Menghapus instalasi agen

`argvus-ai list` menampilkan agen yang terpasang. Jalankan `argvus-ai uninstall` untuk memilih instalasi Hermes, Cursor CLI, atau Kimi yang dikelola ARGVUS, lalu konfirmasi penghapusan. Anda juga dapat menjalankan `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor`, atau `argvus-ai uninstall kimi`. Instalasi dari luar ARGVUS tidak diubah, kecuali instalasi lama Cursor CLI dikenali oleh perintah khusus jika `~/.local/bin/agent` mengarah ke dalam `~/.local/share/cursor-agent/versions/`. Hermes menggunakan penghapus instalasi resminya. Biner Cursor dan Kimi dihapus, sedangkan pengaturan, sesi, dan kredensial pengguna dipertahankan.

Periksa dengan `argvus-ai list`; jalankan `argvus-ai launch gemini` atau pilih dari menu. Autentikasi Google dilakukan di Gemini CLI.

Pemilih GTK menampilkan agen dalam kisi. Gunakan tombol panah untuk berpindah, `/` untuk mencari nama, deskripsi, atau kata kunci dalam bahasa aktif, `Enter` untuk menjalankan, dan `Esc` untuk menutup.

Klik ikon papan klip atau agen AI di bilah tugas untuk membuka panel. Klik ikon yang sama lagi untuk menutupnya.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

Pemilih terminal menampilkan kolom pencarian, daftar agen dengan penghitung, dan panel Rincian berisi deskripsi agen yang dipilih serta tombol **Lari**. Tombol panah memindahkan pilihan, teks yang diketik menyaring daftar, dan `Enter` menjalankan agen yang dipilih. Teks yang ditempel masuk ke kolom pencarian. Dengan mouse, klik agen untuk memilihnya, klik **Lari** untuk menjalankannya, dan gulir roda mouse di atas daftar. Pada `argvus-ai uninstall --tui`, `Enter` meminta konfirmasi dan `Esc` membatalkannya.
