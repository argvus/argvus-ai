---
title: Yapay Zeka Aracıları
description: ARGVUS masaüstünden programlama aracılarını açın.
---

`argvus-ai`, **OpenCode**, **OpenAI Codex** ve **Claude Code** için isteğe bağlı bir masaüstü entegrasyonudur. Paylaşılan bir GTK seçici, uygulama başlatıcı girişleri ve görev çubuğu yardımcı program grubunda robot simgesi sağlar. Aracılar yeni bir ARGVUS terminal penceresinde çalışır ve arayanın çalışma dizinini korur.

Claude Code ilk seçildiğinde Anthropic’in resmî yükleyicisi (`https://claude.ai/install.sh`) ile kurulur. Yükleyici mevcut kullanıcı olarak çalışır ve yerel çalıştırılabilir dosyayı `~/.local/bin/claude` konumuna yükler; paketi kurmak, durumu denetlemek veya seçiciyi iptal etmek indirme başlatmaz. Paket hesapları, API anahtarlarını veya abonelikleri yapılandırmaz; seçilen ajanın kimlik doğrulama istemlerini izleyin.

Kurulum [Installation](/docs/argvus-ai/installation/) ve [Kullanım ve sorun giderme](/docs/argvus-ai/usage/) belgelerini okuyun.

ARGVUS Ferret kullanılabiliyorsa yapay zekâ ajanları menüsünde kodlama ajanlarından önce listelenir.

## Diller

The The The The The The The The `ai` katalog tüm 18'de sağlanmaktadır. ARGVUS arayüz dilleri ve paylaşılanları kullanır `argvus i18n` Seçim ve İngilizce geri çekilme. Seçilen arayüz dili depolanır `ARGVUS_LANGUAGE` Kullanıcının içinde `locale.conf`; Sistem bölgesel yerel ayrı kalır. Çeviriler kullanıcı yapılandırması olmadan veri olarak kurulur.

## Desteklenen aracılar

Bu entegrasyon Arch paketlerindeki OpenCode, Codex, Qwen Code ve Gemini CLI’yi; Anthropic’in resmî yükleyicisiyle Claude Code’u; ayrı kurulduğunda Antigravity’yi; ilk çalıştırmada resmî yükleyicileri kullanan Hermes, Cursor CLI ve Kimi’yi ve bu paketin bağımlı olduğu `argvus-ferret` paketiyle kurulan ARGVUS Ferret’i destekler. ARGVUS tarafından yönetilen harici ajanları listeleme ve kaldırma hakkında bilgi için [kullanım kılavuzuna](usage/) bakın.

Gemini CLI, Arch `gemini-cli` bağımlılığıyla sağlanır ve `gemini` komutu varsa seçicide görünür.
