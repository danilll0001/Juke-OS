# Juke OS: Fortschritt

## Aktueller Stand
- Stufe 1: Basis-ISO (Abgeschlossen)
  - [x] Schritt 1.1: Projektstruktur, `FORTSCHRITT.md` und `GEMINI.md` erstellt.
  - [x] Schritt 1.2: live-build Konfiguration in `config/` (Debian 13 trixie, amd64, iso-hybrid, BIOS/UEFI, main + non-free-firmware, Deutsch/Englisch, schlanke Paketliste ohne LibreOffice/xfce4-goodies, Korrektur `xfce4-wm` zu `xfwm4`).
  - [x] Schritt 1.3: GitHub Actions Workflow (`.github/workflows/build-iso.yml`) mit Debian Trixie Container, Artifact-Upload (7 Tage), SHA256-Prüfsumme und Release-Erstellung bei Tags `v*`.
  - [x] Schritt 1.4: Automatisierter Boot-Test Workflow (`.github/workflows/test-iso.yml`) für BIOS und UEFI mit QEMU, KVM/TCG-Erkennung, Screendumps, ImageMagick-Auswertung und Job-Summary.
- Stufe 2: Branding und Boot (Ausstehend)
- Stufe 3: Launcher Juke TV und TV-Modus (Ausstehend)
- Stufe 4: Setup-Assistent (Ausstehend)
- Stufe 5: Normal-Modus (Ausstehend)
- Stufe 6: Calamares Installer (Ausstehend)
- Stufe 7: Updates (Ausstehend)

## Protokoll
- [2026-12-06] Erstellung von `.github/workflows/test-iso.yml` für automatisierte BIOS- und UEFI-Boot-Tests per QEMU, mit artifact download, KVM/TCG Timeout-Steuerung, QEMU-Monitor Screendumps, ImageMagick-Helligkeitsprüfung und Job-Summary.
- [2026-12-06] Verbesserung von `.github/workflows/test-iso.yml`: Automatischen Tastendruck (`sendkey ret` nach 20s) eingebaut, um das Live-System zu starten. Erstellung von 3 Screenshots pro Modus (60s, 120s, 240s, skaliert bei TCG), striktes OVMF pflash Booten ohne `-bios`-Fallback sowie ISO-EFI-Strukturprüfung per `xorriso` hinzugefügt.
- [2026-12-06] Behebung des UEFI-Testfehlers in `.github/workflows/test-iso.yml`: Robuste Suche nach OVMF-Firmware-Dateien (`OVMF_CODE_4M.fd`, `OVMF_CODE.fd`, etc.), Diagnoseausgabe per `dpkg -L ovmf` und `ls -R`, beschreibbare Kopie der Variablen-Datei im Arbeitsverzeichnis sowie `if: always()` für Screenshot-Analyse und Artifact-Upload ergänzt.
