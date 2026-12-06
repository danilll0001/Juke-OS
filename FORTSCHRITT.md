# Juke OS: Fortschritt

## Aktueller Stand
- Stufe 1: Basis-ISO und Boot
  - [x] Schritt 1: BIOS bootet bis XFCE
  - [x] Schritt 2: UEFI bootet bis XFCE
  - [ ] Schritt 3: Test auf dem Aspire (offen)
- Stufe 2: Branding und Boot
  - [x] Schritt 1a: Logo (SVG mit rx 10) und transparentes Logo erzeugt.
  - [x] Schritt 1b: Boot- und GRUB-Hintergrundbilder (`boot-640x480.png`, `grub-1920x1080.png`) aus `branding/logo.svg` erzeugt.
  - [x] Schritt 1c: Bootloader-Vorlagen nach `config/bootloaders/` kopiert, Hintergründe (`boot-640x480.png` für Syslinux/Isolinux als `splash.png`, `grub-1920x1080.png` für GRUB als `grub-background.png`) gesetzt, Menütitel "Juke OS" und Einträge "Juke OS (Live)" sowie "Juke OS (abgesicherter Modus)" konfiguriert.
- Stufe 3: Launcher Juke TV und TV-Modus (Ausstehend)
- Stufe 4: Setup-Assistent (Ausstehend)
- Stufe 5: Normal-Modus (Ausstehend)
- Stufe 6: Calamares Installer (Ausstehend)
- Stufe 7: Updates (Ausstehend)

## Protokoll
- [2026-12-06] Erstellung von `.github/workflows/test-iso.yml` für automatisierte BIOS- und UEFI-Boot-Tests per QEMU, mit artifact download, KVM/TCG Timeout-Steuerung, QEMU-Monitor Screendumps, ImageMagick-Helligkeitsprüfung und Job-Summary.
- [2026-12-06] Durchführung von Stufe 2 Schritt 1c: Bootloader-Vorlagen (`isolinux`, `syslinux`, `grub2`) integriert, Branding-Hintergrundbilder zugewiesen, Menütitel auf "Juke OS" und Einträge auf "Juke OS (Live)" / "Juke OS (abgesicherter Modus)" angepasst. `FORTSCHRITT.md` aktualisiert.
- [2026-12-06] Bootloader-Vorlagen (syslinux) aus `/usr/share/live/build/bootloaders` nach `config/bootloaders/` kopiert.
