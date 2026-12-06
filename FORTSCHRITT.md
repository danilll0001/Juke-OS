# Juke OS: Fortschritt

## Aktueller Stand
- Stufe 1: Basis-ISO und Boot
  - [x] Schritt 1: BIOS bootet bis XFCE
  - [x] Schritt 2: UEFI bootet bis XFCE
  - [ ] Schritt 3: Test auf dem Aspire (offen)
- Stufe 2: Branding und Boot
  - [x] Schritt 1a: Logo (SVG mit rx 10) und transparentes Logo erzeugt.
  - [x] Schritt 1b: Boot- und GRUB-Hintergrundbilder (`boot-640x480.png`, `grub-1920x1080.png`) aus `branding/logo.svg` erzeugt.
- Stufe 3: Launcher Juke TV und TV-Modus (Ausstehend)
- Stufe 4: Setup-Assistent (Ausstehend)
- Stufe 5: Normal-Modus (Ausstehend)
- Stufe 6: Calamares Installer (Ausstehend)
- Stufe 7: Updates (Ausstehend)

## Protokoll
- [2026-12-06] Erstellung von `.github/workflows/test-iso.yml` für automatisierte BIOS- und UEFI-Boot-Tests per QEMU, mit artifact download, KVM/TCG Timeout-Steuerung, QEMU-Monitor Screendumps, ImageMagick-Helligkeitsprüfung und Job-Summary.
- [2026-12-06] Verbesserung von `.github/workflows/test-iso.yml`: Automatischen Tastendruck (`sendkey ret` nach 20s) eingebaut, um das Live-System zu starten. Erstellung von 3 Screenshots pro Modus (60s, 120s, 240s, skaliert bei TCG), striktes OVMF pflash Booten ohne `-bios`-Fallback sowie ISO-EFI-Strukturprüfung per `xorriso` hinzugefügt.
- [2026-12-06] Durchführung von Stufe 2 Schritt 1b: Erzeugung von `boot-640x480.png` und `grub-1920x1080.png` in `branding/` mit Hintergrund `#0F2A2E`, zentriertem Logo (`logo.svg`) und Text "Juke OS" in Creme `#F5E9D3` (DejaVu Sans). `FORTSCHRITT.md` aktualisiert.
