# Warzone Meta

Pagină gratuită cu **loadout-urile meta din Call of Duty: Warzone** și **toate buff-urile și nerf-urile** pe fiecare armă, cu link la sursă pentru fiecare informație.

👉 **https://kooxvni.github.io/warzone-meta/**

## Instalare pe telefon

- **Android (Chrome):** deschizi linkul și apeși **📲 Instalează** sus în pagină (sau meniul ⋮ → *Instalează aplicația* / *Adaugă pe ecranul de pornire*).
- **iPhone (Safari):** butonul de partajare → *Adaugă pe ecranul principal*.

Aplicația se deschide pe tot ecranul, ca una normală. Datele se actualizează singure când ai internet, iar fără internet vezi ultima versiune descărcată.

## Ce găsești

- **Meta BR** – armele pe roluri (distanță lungă, distanță scurtă, suport sniper, sniper): META, apoi #2, #3…, cu build recomandat, build de streamer și codul gata de copiat.
- **🤪 Crazy Meta** – build-uri de Warzone cu atașament Apex, ordonate după cât de sus le pun sursele.
- **🎨 Camouri Shared** – tutorial pas cu pas pentru camourile Shared (Special) din MW4, cu toate cele 99 de camouri ale celor 33 de arme de la lansare. La fiecare: nivelul armei, cerința pentru Warzone, Multiplayer și DMZ, plus bife salvate pe telefon. Linkul direct e https://kooxvni.github.io/warzone-meta/#camos. Datele se refac cu `python3 scripts/build_camos.py`.
- **Buff / Nerf** – fiecare patch, cu valorile vechi → noi și procentul schimbării. Pe cardul fiecărei arme apare ▲ buff sau ▼ nerf; apeși pe el și vezi exact ce s-a schimbat.

## De unde vin datele

| Ce | Sursă |
|---|---|
| Buff-uri și nerf-uri | Patch notes oficiale – [callofduty.com/patchnotes](https://www.callofduty.com/patchnotes) |
| Clasament pe roluri | [CODMunity](https://codmunity.gg/) |
| „Build recomandat” | consens din CODMunity, DotEsports, Dexerto, GameRant, FPSMeta, TheClick (cât are fiecare armă) |
| Streamer | build-uri de creatori (Cbass, DiazBiffle, Hiken, Haydz…), cu link la sursă |

**Cum se calculează „Build recomandat”:** build-urile din fiecare sursă sunt în `scripts/sources.json`. `python3 scripts/consensus.py` alege pe fiecare slot atașamentul pus de cele mai multe surse (max. 5 sloturi) și scrie rezultatul în `data/meta.json`. Pe card, `3/3` înseamnă că toate cele 3 surse sunt de acord; galben = egalitate între surse.

Datele sunt introduse de mână. Nimic nu se copiază automat de pe alte site-uri.

## Actualizare

**Automat, de 2 ori pe zi (10:43 și 21:43):** o rulare programată (Claude) verifică patch-urile oficiale, tot clasamentul meta pe roluri și tier-uri (CODMunity), build-urile, celelalte surse și build-urile streamerilor, actualizează datele și le publică. Procedura exactă și regulile sunt în [`scripts/ACTUALIZARE.md`](scripts/ACTUALIZARE.md).

În plus, un GitHub Action (`.github/workflows/check-patch.yml`) verifică zilnic pagina oficială de patch notes și deschide un **issue** când apare un patch Warzone nou.

**De mână:**

1. adaugi patch-ul la începutul lui `data/patches.json` (același format ca celelalte);
2. actualizezi `data/meta.json` dacă s-a schimbat meta;
3. schimbi câmpul `updated` din `data/meta.json`.

Dacă modifici `index.html` sau `sw.js`, crește numărul din `CACHE` în `sw.js` (ex. `wzmeta-v2`).

## Notă

Proiect făcut de fani, fără legătură cu Activision sau Raven Software. Probleme sau greșeli: kooxvni@gmail.com
