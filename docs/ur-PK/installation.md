---
title: تنصیب
description: argvus-ai ۔ﮯﮨ ﺎﺗﺎﺟ ﺎﯿﮐ ﻢﮨﺍﺮﻓ ﺡﺮﻃ ﺲﮐ ﻮﮐ ﭧﻨﺠﯾﺍ ﺮﮨ ﮧﮐ ﮟﯿﮭﺠﻤﺳ ﺭﻭﺍ ﮟﯾﺮﮐ ﻝﺎﭩﺴﻧﺍ
---

##                                                              ﮟﯾﺮﮐ ﻝﺎﭩﺴﻧﺍ ﺞﯿﮑﯿﭘ

:ﮯﮨ ﺎﺗﻮﮨ ﻊﺋﺎﺷ ﮞﺎﮨﻭ `argvus-ai` ﯽﮨ ﮯﺴﯿﺟ ،ﮟﯿﮨ ﯽﺌﮔ ﯼﺩ ﺐﯿﺗﺮﺗ ﺰﯾﺮﭨﺯﻮﭙﯾﺭ ARGVU

```sh
sudo pacman -S argvus-ai
```

غیر مطبوعہ مقامی تعمیر کے لیے، argvus-ai سورس ریپوزٹری میں میک validate اور میک بلڈ کو چلائیں، پھر اس کے نتیجے میں .pkg.tar.zst کو build/dist/ سے sudo pacman -U /path/to/package.pkg.tar.zst. Pacman@@/path/to/package.pkg.tar.zst.@@Q0004 پر انحصار کرنے کے قابل ہونا ضروری ہے۔ argvus پیکیج۔

## ﻦﺸﯾﺮﮕﯿﭩﻧﺍ ﭖﺎﭨ ﮏﺴﯾﮈ

Claude Code ۔ﮯﺗﻮﮨ ﮟﯿﮩﻧ

## ﺮﭘ ﻝﺎﻤﻌﺘﺳﺍ ﮧﺒﺗﺮﻣ ﯽﻠﮩﭘ

پیکیج کے لیے `argvus`، `argvus-ferret`، `bash`، `kitty`، `jq`، `curl`، `opencode`، `openai-codex`، `qwen-code` اور `gemini-cli` درکار ہیں۔

## ہٹا دیں۔

```sh
sudo pacman -R argvus-ai
```

ARGVUS AI پیکیج پیکیج انسٹال کرنے کے وقت بیرونی ایجنٹوں کو انسٹال نہیں کرتا ہے۔ Hermes، Cursor CLI اور Kimi پہلی لانچ پر انسٹال کریں؛ ان کا صارف ڈیٹا پیکیج سے باہر رہتا ہے۔ ہٹانے کی ہدایات کے لیے استعمال گائیڈ دیکھیں۔

Arch Extra کا `gemini-cli` پیکیج `argvus-ai` کی انحصاری کے طور پر انسٹال ہوتا ہے؛ npm سے الگ انسٹالیشن درکار نہیں۔

## پہلی بار Claude Code کا استعمال

Claude Code پہلی بار منتخب کرنے پر Anthropic کے سرکاری انسٹالر (`https://claude.ai/install.sh`) سے نصب ہوتا ہے۔ یہ موجودہ صارف کے طور پر چلتا ہے اور مقامی executable کو `~/.local/bin/claude` میں رکھتا ہے؛ پیکیج کی تنصیب، اسٹیٹس کی جانچ یا سلیکٹر منسوخ کرنے سے ڈاؤن لوڈ نہیں ہوتا۔
