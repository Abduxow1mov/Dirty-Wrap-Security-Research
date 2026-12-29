# DIRTY WRAP — Defensive Security Research
### CVE-2026-145930 · Linux kTLS Local Privilege Escalation
**English · O‘zbekcha · Русский**

![Dirty Wrap overview](assets/dirty-wrap-overview.svg)

> This repository explains the vulnerability and helps defenders assess and remediate exposure. It intentionally excludes privilege-escalation payloads and root-shell execution instructions. No exploit execution is claimed.

[🇬🇧 English](#english) · [🇺🇿 O‘zbekcha](#ozbekcha) · [🇷🇺 Русский](#русский)

## English

### What is Dirty Wrap?
Dirty Wrap (CVE-2026-145930) is a local privilege-escalation vulnerability in the Linux kernel's software kTLS transmit path. Incorrect scatter-gather copy-cursor handling around cloned `sk_msg` messages can, under specific conditions, corrupt page-cache contents of a file that an unprivileged local user can read but cannot write. A privileged program that later consumes the affected cached contents may be impacted.

This is a local attack, not a remote unauthenticated network exploit. The corruption is in memory and does not necessarily modify the on-disk file.

### Safe triage
On systems you administer, collect basic facts:
```bash
uname -r
cat /etc/os-release
lsmod | grep -w '^tls' || true
```
These are inventory checks only. They do not establish vulnerability status. Compare the exact kernel package with your distribution's current CVE advisory because vendors backport fixes.

### Remediation
Install the fixed kernel package recommended by your Linux distribution, reboot into it, and verify the active package. Upstream fixed stable releases reported for this issue: **6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9**; mainline **7.4-rc6**. Vendor package advisories take precedence over simple version comparison. If patching is delayed, follow vendor guidance for temporary mitigation; disabling kTLS can disrupt dependent services.

### Project contents
- [Trilingual security advisory](docs/ADVISORY.md)
- [Safe triage guide](docs/SAFE-TRIAGE.md)
- [Static research notes](docs/RESEARCH-NOTES.md)
- [Overview diagram](assets/dirty-wrap-overview.svg)

## O‘zbekcha

### Dirty Wrap nima?
Dirty Wrap (CVE-2026-145930) — Linux yadrosining software kTLS uzatish yo‘lidagi lokal imtiyozlarni oshirish zaifligi. Klonlangan `sk_msg` xabarlarida scatter-gather nusxalash ko‘rsatkichi noto‘g‘ri boshqarilsa, ayrim sharoitlarda oddiy lokal foydalanuvchi o‘qiy oladigan, ammo yoza olmaydigan faylning page-cache tarkibini buzishi mumkin. Keyinchalik imtiyozli dastur shu keshlangan ma’lumotdan foydalansa, xavf yuzaga keladi.

Bu masofaviy, autentifikatsiyasiz hujum emas — lokal tizimda kod bajarish imkonini talab qiladi. O‘zgarish xotirada sodir bo‘ladi va diskdagi faylni albatta o‘zgartirmaydi.

### Xavfsiz tekshiruv
O‘zingiz boshqaradigan tizimda:
```bash
uname -r
cat /etc/os-release
lsmod | grep -w '^tls' || true
```
Bu buyruqlar inventarizatsiya uchundir, zaiflik holatini isbotlamaydi. Kernel paketini distributivingizning joriy CVE e’loni bilan solishtiring: vendorlar tuzatishlarni eski versiyalarga backport qilishi mumkin.

### Bartaraf etish
Distributivingiz tavsiya qilgan tuzatilgan kernel paketini o‘rnating, qayta yuklang va faol paketni tekshiring. Upstream stable tuzatilgan versiyalari: **6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9**; mainline **7.4-rc6**. Oddiy versiya solishtirishdan ko‘ra vendor e’loniga ishoning. Yangilash kechiksa, vaqtinchalik chorani vendor ko‘rsatmasi asosida tanlang; kTLS'ni o‘chirish unga bog‘liq xizmatlarni buzishi mumkin.

### Loyiha tarkibi
- [Uch tilli xavfsizlik e’loni](docs/ADVISORY.md)
- [Xavfsiz tekshiruv qo‘llanmasi](docs/SAFE-TRIAGE.md)
- [Statik tadqiqot qaydlari](docs/RESEARCH-NOTES.md)
- [Umumiy diagramma](assets/dirty-wrap-overview.svg)

## Русский

### Что такое Dirty Wrap?
Dirty Wrap (CVE-2026-145930) — уязвимость локального повышения привилегий в программном пути передачи kTLS ядра Linux. Ошибка обработки курсора scatter-gather при клонировании сообщений `sk_msg` при определённых условиях может повредить page cache файла, который непривилегированный локальный пользователь может читать, но не изменять. Привилегированный процесс, позднее использующий эти кешированные данные, может пострадать.

Это локальная атака, а не удалённая атака без аутентификации. Изменение происходит в памяти и не обязательно меняет файл на диске.

### Безопасная проверка
На системах, которыми вы управляете:
```bash
uname -r
cat /etc/os-release
lsmod | grep -w '^tls' || true
```
Это только инвентаризационные команды, они не доказывают наличие или отсутствие уязвимости. Сверяйте точный пакет ядра с актуальным бюллетенем дистрибутива: поставщики переносят исправления в старые ветки.

### Устранение
Установите исправленный пакет ядра от вашего дистрибутива, перезагрузитесь и проверьте активный пакет. Указанные исправленные upstream stable-версии: **6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9**; mainline **7.4-rc6**. Приоритет имеют бюллетени поставщика, а не простое сравнение номеров версий. Если обновление задерживается, применяйте временные меры по инструкции поставщика; отключение kTLS может нарушить работу зависимых служб.

### Содержимое проекта
- [Уведомление безопасности на трёх языках](docs/ADVISORY.md)
- [Руководство по безопасной проверке](docs/SAFE-TRIAGE.md)
- [Заметки статического исследования](docs/RESEARCH-NOTES.md)
- [Общая схема](assets/dirty-wrap-overview.svg)

## References
- [oss-security disclosure](https://openwall.com/lists/oss-security/2026/12/16/3)
- [CUHK ITSC advisory](https://www.itsc.cuhk.edu.hk/sc/all-it/information-security/information-security-alerts/linux-kernel-tls-ktls-local-privilege-escalation-vulnerability-dirty-wrapcve-2026-145930/)
- [Upstream fix commit](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=80a141905909ae1f46938180e7fb8c7291363c9a)
- [The Hacker News](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)

**Evidence policy:** no fabricated test results, screenshots or video. Any future lab evidence must record the exact image, kernel build, date, method and observed outcome, with secrets redacted.
