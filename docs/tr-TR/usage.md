---
title: Kullanım ve sorun giderme
description: Aracıları seçin, görev çubuğu simgesini kontrol edin ve eksik entegrasyonları teşhis edin.
---

## Bir temsilci açın

**SUPER + A** tuşlarına basın, görev çubuğundaki robota tıklayın veya uygulama başlatıcısından bir ajan seçin. ARGVUS Ferret kullanılabiliyorsa kodlama ajanlarından önce listelenir. Ferret, masaüstü girdisi de dahil olmak üzere `argvus-ferret` paketinden gelir. `curl` ve `bash` mevcutsa Claude Code ilk kullanımda Anthropic’in resmî yükleyicisiyle kurulabilir; **Esc** hiçbir şeyi başlatmadan veya indirmeden seçiciyi kapatır. Seçici, kullanılabilir OpenCode ve Codex çalıştırılabilir kurulumlarını gösterir. Seçici, kullanılabilir OpenCode ve Codex çalıştırılabilir kurulumlarını gösterir.

GTK seçicisinde Ferret seçildiğinde diğer ajanlarla aynı ortalanmış, yüzen Kitty çerçevesinde (1399 × 920) açılır. Dokuz ajan masaüstü girdisi, seçicide gösterilen aynı marka simgelerini kullanır.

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

Claude kurulumu başarısız olursa terminal hatasını ve ağ bağlantısını kontrol edip Claude’u yeniden seçin. Resmî yükleyici kullanıcı olarak çalışır ve `claude` dosyasını `~/.local/bin/claude` konumuna yerleştirir; başlatıcı, kabuk başlangıç dosyalarını değiştirmeden bu dizini başlatılan sürecin PATH’ine ekler. OpenCode ve Codex grafik oturumunun PATH değişkeninden bulunur; kabuk takma adları ve etkileşimli başlangıç betikleri kullanılmaz.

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

Terminal seçici bir arama alanı, sayaçlı ajan listesi ve seçili ajanın açıklamasını ile **Run** düğmesini gösteren Ayrıntılar paneli gösterir. Ok tuşları seçimi taşır, yazılan metin listeyi süzer ve `Enter` seçili ajanı başlatır. Yapıştırılan metin aramaya gider. Fareyle bir ajana tıklayarak seçin, **Run** düğmesine tıklayarak başlatın ve liste üzerinde tekerleği kullanarak kaydırın. `argvus-ai uninstall --tui` içinde `Enter` onay ister, `Esc` ise onayı iptal eder.
