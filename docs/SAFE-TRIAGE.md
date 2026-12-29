# Safe Triage / Xavfsiz tekshiruv / Безопасная проверка

This is a non-invasive workflow for systems you administer. / Bu o‘zingiz boshqaradigan tizimlar uchun xavfsiz tekshiruv. / Это безопасная проверка систем, которыми вы управляете.

## Collect facts / Ma’lumot yig‘ish / Сбор сведений

```bash
uname -r
cat /etc/os-release
lsmod | grep -w '^tls' || true
```

These commands only report system information. They do not prove vulnerability or patch status. Compare the exact kernel package with your distribution's current CVE advisory; vendors may backport fixes.

Bu buyruqlar faqat tizim ma’lumotlarini ko‘rsatadi. Zaiflik bor yoki yo‘qligini isbotlamaydi. Aniq kernel paketini distributivning CVE e’loni bilan tekshiring; vendor tuzatishni eski versiyaga ham qo‘shgan bo‘lishi mumkin.

Эти команды только показывают сведения о системе. Они не подтверждают наличие или отсутствие уязвимости. Сверьте точный пакет ядра с актуальным бюллетенем дистрибутива: поставщики могут переносить исправления в старые версии.

## Remediation / Tuzatish / Исправление
1. Install the vendor-fixed kernel package. / Vendor tuzatgan kernel paketini o‘rnating. / Установите исправленный пакет ядра от поставщика.
2. Reboot into it. / Shu kernelga qayta yuklang. / Перезагрузитесь в это ядро.
3. Verify active kernel and package. / Ishlayotgan kernel va paketni tekshiring. / Проверьте активное ядро и пакет.
4. Treat kTLS-disabling workarounds as temporary; assess impact on dependent services and networking first. / kTLS'ni o‘chirish vaqtinchalik chora; avval xizmatlar va tarmoqqa ta’sirini baholang. / Отключение kTLS — временная мера; сначала оцените влияние на службы и сеть.

## Evidence record / Dalil qaydi / Карточка проверки

| Field | Value |
|---|---|
| Asset / Host | [internal identifier] |
| Distribution | [name and release] |
| Kernel package | [exact package version] |
| Vendor advisory | [URL and checked date] |
| Fixed package installed | [yes/no + version] |
| Reboot and verification | [result] |

A loaded-module check is context only, not a vulnerability verdict. / Modul holati faqat qo‘shimcha ma’lumot. / Состояние модуля — лишь дополнительная информация.
