# Warzone Meta

Pagină gratuită cu **loadout-urile meta din Call of Duty: Warzone** și **toate buff-urile și nerf-urile** pe fiecare armă, cu link la sursă pentru fiecare informație.

👉 **https://kooxvni.github.io/warzone-meta/**

## Ce găsești

- **Meta BR** – armele pe tier-uri (Absolute Meta → Sub medie), cu atașamentele și codul de build gata de copiat.
- **Resurgence** – armele de top pe fiecare rol.
- **Buff / Nerf** – fiecare patch, cu valorile vechi → noi și procentul schimbării. Pe cardul fiecărei arme apare ▲ buff sau ▼ nerf; apeși pe el și vezi exact ce s-a schimbat.

## De unde vin datele

| Ce | Sursă |
|---|---|
| Buff-uri și nerf-uri | Patch notes oficiale – [callofduty.com/patchnotes](https://www.callofduty.com/patchnotes) |
| Clasament meta BR | [CODMunity](https://codmunity.gg/) |
| Loadout-uri | CODMunity și [WZStats](https://wzstats.gg/), cu link pe fiecare card |

Datele sunt introduse de mână în `data/meta.json` și `data/patches.json`. Nimic nu se copiază automat de pe alte site-uri.

## Actualizare

Un GitHub Action (`.github/workflows/check-patch.yml`) verifică zilnic pagina oficială de patch notes. Când apare un patch Warzone nou, deschide un **issue** cu linkul. Apoi:

1. adaugi patch-ul la începutul lui `data/patches.json` (același format ca celelalte);
2. actualizezi `data/meta.json` dacă s-a schimbat meta;
3. schimbi câmpul `updated` din `data/meta.json`.

## Notă

Proiect făcut de fani, fără legătură cu Activision sau Raven Software. Probleme sau greșeli: kooxvni@gmail.com
