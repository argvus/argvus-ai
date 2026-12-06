---
title: Kurulumu
description: argvus-ai'yi yükleyin ve her aracının nasıl sağlandığını anlayın.
---

## Paketi yükleyin

ARGVUS depoları yapılandırılmış Arch Linux'ta, argvus-ai orada yayınlandıktan sonra:

```sh
sudo pacman -S argvus-ai
```

Yayımlanmamış yerel bir derleme için, `argvus-ai` kaynak deposunda `make validate` ve `make build` çalıştırın, ardından ortaya çıkan  `argvus-ai` `.pkg.tar.zst`'yu `build/dist/`'den `sudo pacman -U /path/to/package.pkg.tar.zst` ile kurun. Pacman, ana `argvus` paketi de dahil olmak üzere bağımlılıklarını çözebilmelidir.

Paket için `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` ve `gemini-cli` gerekir.

## Masaüstü entegrasyonu

Güncellenmiş `argvus-hyprland` ve `argvus-shell` paketlerini kullanın. Hyprland, `argvus-ai` tarafından sağlanan isteğe bağlı Lua modülünü yükler. Entegrasyonun Pacman kancası, kurulum veya kaldırma sonrasında standart sistem yapılandırmasını yeniler. Özelleştirilmiş bir kök yapılandırması veya devre dışı bırakılmış otomatik yeniden yükleme, açık bir yeniden yükleme gerektirebilir. Mevcut kişisel kısayol geçersiz kılmaları yetkili olmaya devam eder.

Güncellenmiş `argvus-appearance` projektör, görev çubuğu modülünü korur ve **Kontrol Merkezi > Görünüm > Görev Çubuğu > Simgelemeler > Opsiyonel Modüller > Yapay Zeka Ajanları** ayarına saygı gösterir. Seçenek varsayılan olarak etkindir; değiştirdikten sonra **Uygula**ya tıklayın. Etkinleştirmek, ajanları yüklemez.

## İlk kullanımda Claude Code

Claude Code ilk seçildiğinde Anthropic’in resmî yükleyicisi (`https://claude.ai/install.sh`) ile kurulur. Yükleyici mevcut kullanıcı olarak çalışır ve yerel çalıştırılabilir dosyayı `~/.local/bin/claude` konumuna yükler; paketi kurmak, durumu denetlemek veya seçiciyi iptal etmek indirme başlatmaz.

## Kaldır

```sh
sudo pacman -R argvus-ai
```

Kullanıcıya ait ajan verileri, ayarlar ve kimlik bilgileri korunur.

ARGVUS AI paketi, paket kurulumu sırasında harici aracıları yüklemez. Hermes, Cursor CLI ve Kimi ilk başlatmada yüklenir; kullanıcı verileri paketin dışında kalır. Kaldırma talimatları için kullanım kılavuzuna bakın.

Arch Extra deposundaki `gemini-cli`, `argvus-ai` bağımlılığı olarak kurulur; ayrıca npm kurulumu gerekmez.
