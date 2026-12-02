---
title: Kullanım ve sorun giderme
description: Aracıları seçin, görev çubuğu simgesini kontrol edin ve eksik entegrasyonları teşhis edin.
---

## Bir temsilci açın

**SUPER + A** tuşlarına basın, görev çubuğu robotuna tıklayın veya bir aracının uygulama girişini seçin. Seçici, yürütülebilir OpenCode/Codex kurulumları sunar ve yanlışlık mevcut olduğunda ilk kullanım kurulumu için Claude Kodu sunar. **Esc** herhangi bir şeyi başlatmadan veya indirmeden iptal edilir.Terminal arayanın çalışma dizinini devralır; Grafiksel başlatmalar genellikle oturumun ana dizininden başlar. Belirli bir çalışma dizinine ihtiyaç duyduğunuzda bir proje terminalinden bir aracı başlatın.

## Görev çubuğu görünürlüğüAçın **Kontrol Merkezi > Görünüm > Görev Çubuğu > Simgeler > İsteğe bağlı modüller**, **Yapay Zeka Ajanları**nı açıp kapatın, ardından **Uygula**'ya tıklayın. Robot `group/right-2`'ya aittir; çekmecesi kapalıysa, yardımcı araçlar grubunu genişletin. Tercih `/taskbar/icons/ai_agents_enabled`'dir, varsayılan olarak true’dur ve yeniden oluşturmayı da korur. Yalnızca simgeyi kontrol eder: kısayollar ve masaüstü girdileri kullanılabilir durumda kalır. Çalışma zamanı kullanılabilirliği, etkinleştirilmiş bir simgeyi yine de gizleyebilir.

## Tanısal komutlar

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```

`list` yalnızca yüklü aracıları bildirir. `status` Taskbar JSON'u yayar, `status --check` ise çıkış durumu aracılığıyla yüklü veya kurulabilir bir menü seçeneği olup olmadığını bildirir. Yalnızca Claude seçildiğinde/başlatıldığında kurulumu başlatılabilir; `run-claude` dahili bir terminal giriş noktasıdır.

Kısayol hâlâ eski kombinasyonu kullanıyorsa Denetim Merkezi'nin klavye kısayolları sayfasında kişisel geçersiz kılmayı inceleyin; paketlenmiş varsayılanlar bunun üzerine yazmaz. Görünüm ayarlarını uyguladıktan sonra robot kaybolursa `argvus-appearance`'yu güncelleyin ve görev çubuğu ayarlarını yeniden oluşturun/uygulayın. Oluşturulan Taskbar/Lua dosyalarını doğrudan düzenlemekten kaçının.Eğer Claude kurulumu başarısız olursa, terminal hatalarını, ağ erişimini ve kurulu mise sürümünü kontrol edin, ardından tekrar Claude'u seçin. mise sorguları ev dizininden çalıştırıldığından proje özelindeki bir yapılandırma farklı bir araç seçmez. Sarmalayıcı, grafiksel PATH içinde mise shims gerektirmez. OpenCode/Codex keşfi grafiksel PATH'i kullanır, kabuk takma adları veya etkileşimli başlangıç betikleri olmadan.

[AI Agents](/docs/argvus-ai/) sayfasına dönün.

Ajanlar, `ARGVUS AI Agent` başlıklı ortalanmış bir yüzen Kitty penceresinde, ARGVUS başlığı ve altbilgisi ile açılır. Ajan penceresini kapatmak için **Ctrl + E** tuşuna basın. Bu kısayol çerçeve tarafından ayrılmıştır; Esc ve Ctrl+C ajan tarafından kullanılabilir durumda kalır.

Özel Kitty profili `ai-agents` sekmeleri gizler ve sekmeler, bölmeler ve tam ekran için devralınan kısayolları temizler. Pano kısayolları Ctrl+Shift+C ve Ctrl+Shift+V kullanılabilir durumda kalır. Oluşturulan yapılandırması ARGVUS önbellek dizini altındaki `kitty-tui/kitty-ai-agents.conf`'dur. Hyprland modülü paketi, 1399 × 920'de `argvus-ai` sınıfına sahip pencereleri yüzdürür ve ortalar.

## Aracıları kaldırma

`argvus-ai list` yüklü aracıları gösterir. ARGVUS tarafından yönetilen Hermes, Cursor CLI veya Kimi kurulumunu seçip kaldırmayı onaylamak için `argvus-ai uninstall` komutunu çalıştırın. `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor` veya `argvus-ai uninstall kimi` komutlarını doğrudan da kullanabilirsiniz. ARGVUS dışındaki kurulumlara dokunulmaz; ancak açık Cursor komutu, `~/.local/bin/agent` yolu `~/.local/share/cursor-agent/versions/` içindeki bir yürütülebilir dosyaya çözülüyorsa eski Cursor CLI kurulumunu tanır. Hermes’in resmi kaldırma aracı kullanılır. Cursor ve Kimi ikilileri kaldırılır; kullanıcı ayarları, oturumları ve kimlik bilgileri korunur.

`argvus-ai list` ile kontrol edin; `argvus-ai launch gemini` komutunu çalıştırın veya menüden seçin. Google girişi Gemini CLI içinde yapılır.

GTK seçicisi ajanları bir ızgarada gösterir. Ok tuşlarıyla gezinin, `/` ile etkin dilde ada, açıklamaya veya anahtar kelimeye göre arayın, `Enter` ile başlatın ve `Esc` ile kapatın.

Paneli açmak için görev çubuğundaki pano veya yapay zekâ ajanları simgesine tıklayın. Kapatmak için aynı simgeye tekrar tıklayın.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```
