# Procedura de actualizare automată (de 2 ori pe zi)

Fișierul ăsta e folosit de rularea automată zilnică (Claude) și de oricine actualizează datele de mână.
Regula de bază: **nu se schimbă nimic fără dovadă verificată direct pe sursă.** Dacă o informație nu poate fi confirmată, rămâne cum e.

## Ce urmărim (și ce NU)

- Doar **Warzone Battle Royale**. Fără Resurgence, fără Multiplayer (excepție: tab-ul Crazy Meta poate folosi un build de MP dacă e marcat ca atare).
- Doar **meta** (cât de bun e build-ul), **nu popularitatea** (pick rate, usage). GGRanked și cifrele de pick rate nu se folosesc.
- **WZStats nu se folosește** (nu e actualizat). La fel nici site-urile care copiază din el (botlobbies) sau din CODMunity (TourneyTime). warzoneloadout.games e site-ul CODMunity, nu sursă separată.
- Pe carduri nu apar ranguri/tier-uri date de surse. Ordinea din aplicație = ordinea CODMunity pe rol.

## Fișiere

| Fișier | Ce conține |
|---|---|
| `data/meta.json` | `updated` (data ultimei actualizări), `modes.br.tiers[]` → `weapons[]` (`name`, `category`, `role`, `code`, `loadout`, `loadoutSource`). Ordinea în listă = rangul în rol (tier-urile de sus în jos, în tier ordinea din listă). Rolurile: `Long Range`, `Close Range`, `Sniper Support`, `Sniper`. |
| `scripts/sources.json` | pe cheie `"Armă\|Rol"`: `sources[]` (`name`, `url`, `date`, `slots{}`) din surse independente + `streamer` (`name`, `url`, `date`, `slots{}`, `note`). |
| `data/patches.json` | listă de patch-uri, cel mai nou primul (`date`, `title`, `url`, `devNote`, `global`, `newItems`, `weapons`). |
| `data/crazy.json` | build-uri cu atașament Apex, ordonate după cât de sus le pun sursele în meta de Warzone. |

Câmpurile `consensus` și `streamer` din `meta.json` **nu se scriu de mână**: după orice schimbare în `sources.json` rulezi `python3 scripts/consensus.py`.

## Pașii

1. **Patch oficial nou?** callofduty.com/patchnotes (doar intrările Warzone). Dacă e unul nou față de primul din `data/patches.json`: îl adaugi la început, cu valorile vechi → noi pe fiecare armă, exact ca în patch notes. Dacă a schimbat atașamente, verifici build-urile afectate.
2. **Tot topul meta, de la zero, la fiecare rulare.** Nu verifici doar atașamente: refaci întregul clasament pe fiecare rol (Long Range, Close Range, Sniper Support, Sniper), pe toate tier-urile, de sus până jos.
   - Surse: pagina Warzone meta de pe codmunity.gg (+ warzoneloadout.games, același clasament) și pagina **fiecărei** arme din listă (`codmunity.gg/weapon/mw4/<armă>`, secțiunea „Warzone Meta Rankings”, care arată tier-ul pe fiecare rol).
   - Construiești lista completă (armă, rol, tier, ordinea în rol) și o compari cu `meta.json`: arme urcate/coborâte între tier-uri, ordine schimbată în tier, arme noi intrate în clasament, arme ieșite din clasament, roluri noi/eliminate la o armă. Le aplici pe toate.
   - Ordinea în tier pentru un rol = ordinea în care CODMunity afișează armele acelui rol (inclusiv badge-urile #1/#2/#3 pe rol).
   - Fiecare schimbare de tier se confirmă din **două** locuri (pagina meta + pagina armei, sau codmunity.gg + warzoneloadout.games). Rezumatele automate de pagini au mai greșit; dacă cele două nu se potrivesc, lași cum e și raportezi.
   - Pentru **fiecare** armă din clasament verifici și build-ul CODMunity de Warzone pentru rolul ei: dacă s-a schimbat → `loadout`, `code`, `loadoutSource.updated` în `meta.json` și sursa CODMunity în `sources.json`; armă nouă → o adaugi cu `category`, `role`, build și cod.
   - Armele care ies din clasament se scot din `meta.json` (și cheia lor din `sources.json`).
3. **Celelalte surse pentru „Build recomandat”** (FPSMeta, Dexerto, DotEsports, GameRant, TheClick): dacă au data mai nouă decât cea din `sources.json`, actualizezi build-ul. Doar build-uri de Warzone, doar MW4.
4. **Streamer.** Build-uri noi (după ultimul patch) de la creatori cunoscuți (DiazBiffle, Cbass, Hiken, Haydz, MrMarvel TV, Metaphor…), luate de pe pagina lor de profil CODMunity sau de pe o pagină care listează explicit atașamentele. Fără build-uri ghicite sau incomplete.
5. **Crazy Meta, tot clasamentul.** Refaci ordinea tuturor build-urilor cu Apex după cât de sus le pun sursele acum în meta de Warzone (CODMunity, FPSMeta…); adaugi build-urile Apex noi cu build complet de Warzone și le scoți pe cele pe care nu le mai recomandă nicio sursă. Actualizezi `data/crazy.json`. Build-urile cu `source.name == "Ioan"` nu se ating.
6. `python3 scripts/consensus.py`, apoi pui `updated` în `meta.json` la data de azi **doar dacă s-a schimbat ceva**.
7. Test: pornești `python3 -m http.server` și deschizi pagina (Playwright) — fără erori în consolă, fiecare rol are un card META.
8. Commit în română cu ce s-a schimbat și de unde, apoi push pe `main`. GitHub Pages publică singur în ~1 minut.

Dacă nu s-a schimbat nimic, nu se face commit.
