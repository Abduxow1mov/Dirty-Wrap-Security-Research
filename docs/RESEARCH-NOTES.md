# Static Research Notes / Statik tahlil / Заметки статического анализа

## Scope
This document describes the user-supplied Python PoC at a conceptual level. The exploit source is not redistributed here. No exploit was executed and no successful compromise is claimed.

## Code anatomy (English)
- `socket`: creates a loopback TCP socket used by the kTLS path.
- `setsockopt`: attaches the TLS upper-layer protocol and configures transmit-side TLS state.
- `ctypes`: calls libc `splice` and `vmsplice`.
- `PAYLOAD`: contains x86-64 machine code intended to change credentials and execute a shell.
- `/bin/su`: privileged target whose in-memory page-cache contents the PoC attempts to alter.
- `os.execl`: attempts to execute the target after the corruption loop.

## O‘zbekcha
- `socket` — kTLS yo‘lida ishlatiladigan loopback TCP socket yaratadi.
- `setsockopt` — TLS protokol qatlamini ulaydi va uzatish holatini sozlaydi.
- `ctypes` — libc ichidagi `splice` va `vmsplice` chaqiruvlariga murojaat qiladi.
- `PAYLOAD` — credential'larni o‘zgartirish va shell ishga tushirishga mo‘ljallangan x86-64 mashina kodi.
- `/bin/su` — PoC xotiradagi page-cache tarkibini o‘zgartirishga urinadigan imtiyozli dastur.
- `os.execl` — buzish siklidan keyin targetni ishga tushirishga urinadi.

## Русский
- `socket` — создаёт loopback TCP-сокет для пути kTLS.
- `setsockopt` — подключает TLS upper-layer protocol и настраивает передачу TLS.
- `ctypes` — вызывает функции libc `splice` и `vmsplice`.
- `PAYLOAD` — содержит машинный код x86-64, предназначенный для изменения credentials и запуска shell.
- `/bin/su` — привилегированная цель, содержимое page cache которой PoC пытается изменить.
- `os.execl` — пытается запустить целевой файл после цикла повреждения.

## Limitations and evidence policy
Static inspection cannot determine whether a specific host is exploitable. A missing `tls` entry in `lsmod` is not proof of patch status. Future lab evidence must identify the lab image, exact kernel build, date, method and observed result. Do not fabricate screenshots, logs, videos or success claims. Redact credentials, tokens, addresses and personal data.
