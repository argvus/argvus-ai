---
title: التثبيت
description:                               .ﻞﻴﻛﻭ ﻞﻛ ﺪﻳﻭﺰﺗ ﻢﺘﻳ ﻒﻴﻛ ﻢﻬﻓﺍﻭ argvus-ai ﺖﻴﺒﺜﺘﺑ ﻢﻗ
---

##                                                               ﺔﻣﺰﺤﻟﺍ ﺖﻴﺒﺜﺘﺑ ﻢﻗ

     :ﻙﺎﻨﻫ `argvus-ai` ﺮﺸﻧ ﺩﺮﺠﻤﺑ ،ARGVUS ﺕﺎﻋﺩﻮﺘﺴﻣ ﻦﻳﻮﻜﺗ ﻊﻣ ﺲﻜﻨﻴﻟ ﺵﺭﺃ ﻰﻠﻋ

```sh
sudo pacman -S argvus-ai
```

تتطلب الحزمة `argvus` و`argvus-ferret` و`bash` و`kitty` و`jq` و`curl` و`opencode` و`openai-codex` و`qwen-code` و`gemini-cli`.

##                                                               ﺐﺘﻜﻤﻟﺍ ﺢﻄﺳ ﻞﻣﺎﻜﺗ

Claude ﺩﻮﻛ . ءﻼ﻿ﻛﻮﻟﺍ ﺖﺒﺜﻳ ﻻ﻿

## ﻝﻭﻷ﻿ﺍ ﻡﺍﺪﺨﺘﺳﻻ﻿ﺍ ﺪﻨﻋ

## إزالة

```sh
sudo pacman -R argvus-ai
```

لا تقوم حزمة ARGVUS AI بتثبيت عوامل خارجية في وقت تثبيت الحزمة. تثبيت Hermes وCursor CLI وKimi عند الإطلاق الأول؛ تظل بيانات المستخدم الخاصة بهم خارج الحزمة. راجع دليل الاستخدام للحصول على تعليمات الإزالة.

تُثبّت حزمة `gemini-cli` من Arch Extra كاعتمادية لـ `argvus-ai`؛ ولا يلزم تثبيت منفصل عبر npm.

## Claude Code عند الاستخدام الأول

يُثبَّت Claude Code عند اختياره أول مرة باستخدام أداة Anthropic الرسمية (`https://claude.ai/install.sh`). تعمل الأداة بصلاحيات المستخدم الحالي وتثبّت الملف التنفيذي الأصلي في `~/.local/bin/claude`؛ ولا يؤدي تثبيت الحزمة أو فحص الحالة أو إلغاء المحدد إلى تنزيله.
