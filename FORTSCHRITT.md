# Juke OS: Fortschritt

## Aktueller Stand
- Stufe 1: Basis-ISO (Abgeschlossen)
  - [x] Schritt 1.1: Projektstruktur, `FORTSCHRITT.md` und `GEMINI.md` erstellt.
  - [x] Schritt 1.2: live-build Konfiguration in `config/` (Debian 13 trixie, amd64, iso-hybrid, BIOS/UEFI, main + non-free-firmware, Deutsch/Englisch, schlanke Paketliste ohne LibreOffice/xfce4-goodies, Korrektur `xfce4-wm` zu `xfwm4`).
  - [x] Schritt 1.3: GitHub Actions Workflow (`.github/workflows/build-iso.yml`) mit Debian Trixie Container, Artifact-Upload (7 Tage), SHA256-Prüfsumme und Release-Erstellung bei Tags `v*`.
- Stufe 2: Branding und Boot (Ausstehend)
- Stufe 3: Launcher Juke TV und TV-Modus (Ausstehend)
- Stufe 4: Setup-Assistent (Ausstehend)
- Stufe 5: Normal-Modus (Ausstehend)
- Stufe 6: Calamares Installer (Ausstehend)
- Stufe 7: Updates (Ausstehend)
