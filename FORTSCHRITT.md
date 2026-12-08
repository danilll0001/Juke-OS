# Juke OS: Fortschritt

## Aktueller Stand
- Stufe 1: Basis-ISO und Boot
  - [x] Schritt 1: BIOS bootet bis XFCE
  - [x] Schritt 2: UEFI bootet bis XFCE
  - [ ] Schritt 3: Test auf dem Aspire (offen)
- Stufe 2: Branding und Boot
  - [x] Schritt 1: Boot-Menü, Name (fertig gebaut, wartet auf Build-Ergebnis)
  - [x] Schritt 1a: Logo (SVG mit rx 10) und transparentes Logo erzeugt.
  - [x] Schritt 1b: Boot- und GRUB-Hintergrundbilder (`boot-640x480.png`, `grub-1920x1080.png`) aus `branding/logo.svg` erzeugt.
  - [x] Schritt 1c: Bootloader-Vorlagen nach `config/bootloaders/` kopiert, Hintergründe (`boot-640x480.png` für Syslinux/Isolinux als `splash.png`, `grub-1920x1080.png` für GRUB als `grub-background.png`) gesetzt, Menütitel "Juke OS" und Einträge "Juke OS (Live)" sowie "Juke OS (abgesicherter Modus)" konfiguriert.
  - [x] Schritt 1d: Desktop-Wallpaper `branding/wallpaper-1920x1080.png` mit Farbverlauf (#0F2A2E nach #153B41) und zentriertem 14%-Logo (35% Deckkraft) erzeugt.
  - [x] Schritt 2a: Desktop-Wallpaper mit Farbverlauf und zentriertem Logo (151px, 35% Deckkraft) via `make_wallpaper.py` erzeugt (erledigt).
  - [x] Schritt 2b: Wallpaper nach `config/includes.chroot/usr/share/backgrounds/juke/wallpaper.png` kopiert und LightDM-Greeter-Konfiguration (`50-juke.conf`) angelegt (Schritt 2b erledigt).
- Stufe 3: Launcher Juke TV und TV-Modus (Ausstehend)
- Stufe 4: Setup-Assistent (Ausstehend)
- Stufe 5: Normal-Modus (Ausstehend)
- Stufe 6: Calamares Installer (Ausstehend)
- Stufe 7: Updates (Ausstehend)

## Protokoll
- [2026-12-06] Skript `generate_assets.py` nach `branding/` verschoben und Pfade im Skript angepasst.
- [2026-12-06] Live-Build-Bootparameter `user-fullname=Juke` in `config/binary` (`LB_BOOTAPPEND_LIVE`) ergänzt.
- [2026-12-06] Live-Build-Hook `config/hooks/normal/0100-juke-name.hook.chroot` erstellt, um `NAME` und `PRETTY_NAME` in `/usr/lib/os-release` auf "Juke OS" zu setzen.
- [2026-12-06] Syslinux-Hintergrundbild in `config/bootloaders/syslinux/splash.png` durch `branding/boot-640x480.png` ersetzt.
- [2026-12-06] Erstellung von `.github/workflows/test-iso.yml` für automatisierte BIOS- und UEFI-Boot-Tests per QEMU, mit artifact download, KVM/TCG Timeout-Steuerung, QEMU-Monitor Screendumps, ImageMagick-Helligkeitsprüfung und Job-Summary.
- [2026-12-06] Live-Build-Bootloader in Debian Trixie via GitHub Actions inspiziert und in `docs/live-build-bootloaders.txt` gespeichert.
- [2026-12-06] Desktop-Wallpaper `branding/wallpaper-1920x1080.png` mit Farbverlauf (#0F2A2E nach #153B41) und zentriertem 14%-Logo (35% Deckkraft) in `branding/generate_assets.py` implementiert und erzeugt.
- [2026-12-06] Wallpaper nach `config/includes.chroot/usr/share/backgrounds/juke/wallpaper.png` kopiert und LightDM-Greeter-Konfiguration (`50-juke.conf`) für den Login-Hintergrund eingerichtet.
- [2026-12-08] Desktop aufgebhübscht: Desktop-Icons in `juke-wallpaper` Skript per `xfconf-query` deaktiviert, `plank`, `arc-theme` und `papirus-icon-theme` zur Paketliste hinzugefügt, sowie Live-Build-Hook `0200-juke-theme.hook.chroot` für Arc-Dark Theme, Papirus-Dark Icons und XFWM4-Konfiguration erstellt.

## Offen (später)
- Boot-Menü BIOS: Text "Boot menu" und Liste überlappen das Logo. Logo im Bild höher setzen (branding/generate_assets.py).
- UEFI-Boot-Menü ansehen: uefi-screenshot-10s.png fehlt im Test.
- Test auf dem Aspire per USB (Rufus, MBR, DD-Modus).

## Nächster Schritt nach dem Hintergrund: Home-Screen/Desktop aufhübschen (Normal-Modus)
Der Standard-XFCE-Desktop sieht hässlich aus. Ziel: modern, dunkel, passend zum Juke-Logo (#0F2A2E, #F5E9D3, #FFB454).
- Desktop-Icons weg (Floppy Disk, File System, Trash, Home), sauberer Desktop
- Dunkles GTK-Theme und modernes Icon-Set (Pakete in trixie prüfen), Akzentfarbe Orange
- Obere Leiste schlanker (Uhr, WLAN, Ton, Akku), unten ein Dock (macOS-ähnlich)
- Schrift, Fensterrahmen, Mauszeiger, Anmeldebild im selben Stil
- Muss auf 4 GB RAM flüssig laufen (Effekte abschaltbar)

## Später (Stufe 5): Dock und Fensterknöpfe im Normal-Modus
- Dock genau wie macOS: Icons heben/vergrößern sich beim Darüberfahren (Zoom), laufende Apps mit Punkt, Papierkorb am Ende. Kandidat: Plank (leicht, hat Zoom), Paketname in trixie prüfen.
- Fensterknöpfe (Schließen, Minimieren, Maximieren) in den Einstellungen wählbar: Mac-Stil (links, farbige Punkte), Windows-Stil (rechts, eckig), Linux-Stil (rechts, rund). Umsetzung über xfwm4-Theme und button_layout.
- Alles abschaltbar für schwache Hardware (Animationen aus).
