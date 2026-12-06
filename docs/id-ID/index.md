---
title: Agen AI
description: Buka agen pemrograman dari desktop ARGVUS.
---

`argvus-ai` adalah integrasi desktop opsional untuk **OpenCode**, **OpenAI Codex** dan **Claude Code**. Ini menyediakan pemilih GTK bersama, entri peluncur aplikasi dan ikon robot di grup utilitas bilah tugas. Agen berjalan di jendela terminal ARGVUS baru dan mempertahankan direktori kerja pemanggil.

Buka pemilih dengan **SUPER + A** atau klik **nf-md-robot** di taskbar, di samping mikrofon dan kontrol audio. Anda juga dapat memilih agen individual di peluncur aplikasi.

Claude Code dipasang saat pertama kali dipilih menggunakan pemasang resmi Anthropic (`https://claude.ai/install.sh`). Pemasang berjalan sebagai pengguna saat ini dan memasang executable native di `~/.local/bin/claude`; pemasangan paket, pemeriksaan status, atau pembatalan pemilih tidak mengunduhnya. Paket tidak mengatur akun, kunci API, atau langganan; ikuti petunjuk autentikasi dari agen yang dipilih.

Baca [Instalasi](/docs/argvus-ai/installation/) dan [Penggunaan dan pemecahan masalah](/docs/argvus-ai/usage/).

Jika tersedia, ARGVUS Ferret muncul pertama di menu agen AI, sebelum agen pemrograman.

## Bahasa

The `ai` katalog disediakan dalam semua 18 ARGVUS antar bahasa dan menggunakan berbagi `argvus i18n` seleksi dan mundur Inggris. Bahasa antar muka yang dipilih disimpan sebagai `ARGVUS_LANGUAGE` di pengguna `locale.conf`; sistem lokal regional tetap terpisah. Terjemahan diinstal sebagai data tanpa konfigurasi pengguna menulis.

## Agen yang didukung

Integrasi ini mendukung OpenCode, Codex, Qwen Code, dan Gemini CLI dari paket Arch; Claude Code melalui pemasang resmi Anthropic; Antigravity jika dipasang terpisah; Hermes, Cursor CLI, dan Kimi melalui pemasang resmi saat pertama dijalankan; serta ARGVUS Ferret, yang dipasang oleh paket `argvus-ferret` yang menjadi dependensi paket ini. Lihat [panduan penggunaan](usage/) untuk cara melihat daftar dan menghapus agen eksternal yang dikelola ARGVUS.

Gemini CLI disediakan sebagai dependensi Arch `gemini-cli` dan muncul di pemilih saat perintah `gemini` tersedia.
