# Lecția în 60 de secunde

Aplicație pentru WAI 2026 Hackathon, Tema 4 „The Lesson in 60 Seconds”. Transformă un capitol de manual într-o lecție interactivă de aproximativ 60 de secunde, în care fiecare afirmație trimite la propoziția exactă din manual.

## Ce face

- **Creează lecție:** încărcare PDF, Word, TXT, fotografii sau text lipit; extracție, analiză, generare, verificare și compoziție vizuală.
- **Urmărește & explorează:** clip interactiv cu 5–6 scene, subtitrări, narațiune în română sau engleză (voce sintetizată sau înregistrare umană). Orice element se poate atinge pentru a vedea sursa.
- **Infografic:** diagramă interactivă generată după tipul capitolului (celulă, cronologie, ciclu, formulă, grafic, schemă geografică, hartă conceptuală).
- **Material sursă:** textul extras, căutabil, cu bibliografia și propozițiile citate evidențiate.
- **Verificare:** fiecare afirmație comparată cu sursa (Verificat / De revizuit / Nesusținut), revizuire umană, caz de eșec demonstrativ, raport descărcabil.
- **Test de cunoștințe:** 3 întrebări și mod de retenție pentru 5 elevi.
- **Măsurare:** set de 30 de afirmații cu răspuns cunoscut, acuratețe și formula de calcul.
- **Pitch 2 minute:** cronometru, scenariu cu cifrele reale și răspunsuri pentru juriu.

## Cum se rulează

Aplicația este un singur fișier: `index.html`.

| Unde | Ce funcționează |
|---|---|
| **Ca artefact Claude** (claude.ai) | Totul, inclusiv generarea cu AI, verificarea AI, OCR pe fotografii, traducerea în engleză și vocea Claude. |
| **Deschis direct în browser** sau pe **GitHub Pages** | Mod extractiv fără AI (lecția se construiește din propozițiile textului), verificarea locală, voci din browser, înregistrare umană, test, măsurare locală, pitch. |

Funcțiile AI folosesc capabilitățile oferite de Claude artefactelor (`window.claude`), care nu există în afara claude.ai. Fără ele, aplicația spune clar ce nu este disponibil și trece la variantele locale.

**GitHub Pages:** Settings › Pages › Deploy from a branch › `main` / root. Pagina va fi la `https://<utilizator>.github.io/<repo>/`.

**Cea mai naturală voce:** Microsoft Edge (Alina, Emil, Guy, Ryan — voci „Natural”) sau o înregistrare umană încărcată în player.

## Date și confidențialitate

- Lecțiile, rezultatele testelor și înregistrările se salvează doar în browserul în care au fost create (localStorage și IndexedDB). Nu se mută automat pe alt dispozitiv.
- Emailurile, telefoanele și CNP-urile din documentele încărcate sunt eliminate înainte de procesare.
- Materialele demonstrative incluse sunt texte scrise pentru demonstrație, nu conținut oficial de manual.

## Teste

`tests/qa.py` rulează un parcurs automat al tuturor funcțiilor (Playwright + Chromium), cu AI, voce și descărcări simulate (`tests/mock.js`).

```bash
pip install playwright && playwright install chromium
python3 tests/qa.py
```
