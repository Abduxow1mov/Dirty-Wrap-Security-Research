# Security Advisory / Xavfsizlik e’loni / Уведомление безопасности

## English
**ID:** CVE-2026-145930 · **Class:** Local privilege escalation · **Component:** Linux software kTLS transmit path.

Dirty Wrap involves incorrect scatter-gather copy-cursor handling around cloned `sk_msg` messages. Under specific conditions, an unprivileged local user may corrupt page-cache contents of a file they can read but cannot write. A privileged process that later consumes the cached contents may be affected. This requires local code execution; it is not a remote unauthenticated attack.

**Defender response:** inventory the exact kernel package and distribution; check the vendor CVE advisory; install the vendor-fixed kernel; reboot and verify. Do not use public exploit code on production systems. Module-disabling workarounds can disrupt services and should follow vendor guidance.

Upstream fixed stable versions reported: 6.1.195, 6.6.165, 6.12.122, 6.18.68 and 7.3.9; mainline 7.4-rc6. Vendor backports mean version strings alone are not conclusive.

## O‘zbekcha
**ID:** CVE-2026-145930 · **Turi:** Lokal imtiyozlarni oshirish · **Komponent:** Linux software kTLS uzatish yo‘li.

Dirty Wrap klonlangan `sk_msg` xabarlarida scatter-gather nusxalash ko‘rsatkichining noto‘g‘ri boshqarilishi bilan bog‘liq. Muayyan sharoitlarda oddiy lokal foydalanuvchi o‘qiy oladigan, ammo yoza olmaydigan faylning page-cache tarkibini buzishi mumkin. Keyinchalik imtiyozli jarayon shu keshlangan ma’lumotdan foydalansa, xavf tug‘iladi. Buning uchun tizimda lokal kod bajarish imkoniyati kerak; bu masofaviy, autentifikatsiyasiz hujum emas.

**Himoya chorasi:** aniq kernel paketi va distributivni aniqlang; vendor CVE e’lonini tekshiring; tuzatilgan kernelni o‘rnating; qayta yuklab, versiyani tekshiring. Ommaviy exploit kodini production tizimda ishlatmang. Modulni o‘chirish xizmatlarga ta’sir qilishi mumkin, faqat vendor ko‘rsatmasiga amal qiling.

Upstream stable tuzatilgan versiyalari: 6.1.195, 6.6.165, 6.12.122, 6.18.68 va 7.3.9; mainline 7.4-rc6. Vendor backportlari sabab versiya raqami yakka o‘zi xulosa uchun yetarli emas.

## Русский
**ID:** CVE-2026-145930 · **Класс:** локальное повышение привилегий · **Компонент:** программный путь передачи kTLS ядра Linux.

Dirty Wrap связан с некорректной обработкой курсора scatter-gather копирования при клонировании сообщений `sk_msg`. При определённых условиях непривилегированный локальный пользователь может повредить page cache файла, который он может читать, но не изменять. Привилегированный процесс, позднее использующий эти кешированные данные, может пострадать. Требуется возможность локального выполнения кода; это не удалённая атака без аутентификации.

**Защита:** определите точный пакет ядра и дистрибутив; проверьте бюллетень CVE поставщика; установите исправленное ядро; перезагрузитесь и проверьте версию. Не запускайте публичный эксплойт на производственных системах. Отключение модуля может нарушить работу служб — следуйте инструкциям поставщика.

Указанные исправленные upstream stable-версии: 6.1.195, 6.6.165, 6.12.122 и 6.18.68, 7.3.9; mainline 7.4-rc6. Из-за backport исправлений номер версии сам по себе не является окончательным доказательством.
