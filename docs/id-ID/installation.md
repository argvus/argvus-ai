---
title: Instalasi
description: Pasang argvus-ai dan pahami bagaimana setiap agen disediakan.
---

## Pasang paket

Di Arch Linux dengan repositori ARGVUS dikonfigurasi, setelah `argvus-ai` diterbitkan di sana:

```sh
sudo pacman -S argvus-ai
```

Untuk build lokal yang belum dipublikasikan, jalankan `make validate` dan `make build` di repositori sumber `argvus-ai`, kemudian pasang `.pkg.tar.zst` yang dihasilkan dari `build/dist/` dengan `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman harus mampu menyelesaikan dependensinya, termasuk paket `argvus` utama.

Paket ini memerlukan `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code`, dan `gemini-cli`.

## Integrasi Desktop

## Penggunaan pertama Claude Code

Claude Code dipasang saat pertama kali dipilih menggunakan pemasang resmi Anthropic (`https://claude.ai/install.sh`). Pemasang berjalan sebagai pengguna saat ini dan memasang executable native di `~/.local/bin/claude`; pemasangan paket, pemeriksaan status, atau pembatalan pemilih tidak mengunduhnya.

## Hapus

```sh
sudo pacman -R argvus-ai
```

Data, pengaturan, dan kredensial agen milik pengguna tetap tersimpan.

Paket AI ARGVUS tidak menginstal agen eksternal pada waktu instalasi paket. Hermes, Cursor CLI dan Kimi diinstal pada peluncuran pertama; data pengguna mereka tetap berada di luar paket. Lihat panduan penggunaan untuk instruksi penghapusan.

Paket `gemini-cli` dari Arch Extra dipasang sebagai dependensi `argvus-ai`; npm terpisah tidak diperlukan.
