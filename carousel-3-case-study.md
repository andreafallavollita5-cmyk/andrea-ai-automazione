# CAROUSEL 3: Case Study - Da Excel a Dashboard Live (8 slides)

## Slide 1 - Cover
**Visual:** Before/After split - Excel caotico (sinistra) vs Dashboard pulita (destra)
**Copy:**
**Case Study: Lead Reporting**
Da foglio Excel condiviso → Dashboard automatica + report per destinatario

## Slide 2 - Il Problema
**Visual:** Problem icons with metrics
**Copy:**
**Il problema:**
• 3 persone, 4h/settimana ciascuna = 12h totali
• Dati da 5 fonti (CRM, Ads, Email, Web, Referral)
• Mapping manuale → errori → rielaborazione
• Report diversi per: Sales, Marketing, Direction

## Slide 3 - La Soluzione
**Visual:** Solution diagram: 5 boxes connessi
**Copy:**
**La soluzione (Python + Streamlit):**
1. Pipeline automatica: estrae → normalizza → valida
2. Regole di mapping configurabili (no hardcode)
3. Dashboard live con filtri periodo/team/canale
4. Report Excel automatici per ogni destinatario
5. Invio programmato (email/Slack) — approvazione umana opzionale

## Slide 4 - Risultati
**Visual:** 4 metric boxes con numeri grandi
**Copy:**
**Risultati:**
⏱️ Da 12h/settimana totali → 15 min (setup) + 0h ricorrenti
🎯 Zero errori di mapping da go-live
📊 4 report automatici / settimana consegnati puntuali
👥 Team riallocato su analisi, non data entry

## Slide 5 - Tech Stack
**Visual:** Technology logos/icons
**Copy:**
**Stack:**
Python (pandas, openpyxl), Streamlit, SMTP/Slack API, GitHub Actions (scheduling)

## Slide 6 - Vincoli Rispettati
**Visual:** Shield/check icons per ogni vincolo
**Copy:**
**Vincoli rispettati:**
• Dati sensibili mai usciti dall'ambiente
• Approvazione umana su invii esterni
• Regole modificabili da non-tecnici (config YAML)

## Slide 7 - Applicabilità
**Visual:** Your photo + 3 use case cards
**Copy:**
**Lo stesso schema si adatta a:**
• Reporting commerciale
• Consolidamento dati operativi
• Distribuzione periodica report ai team
Qualsiasi processo con: fonti multiple + regole + destinatari diversi

## Slide 8 - CTA
**Visual:** QR Calendly + 'Commenta AI' + GitHub link
**Copy:**
**Hai un reporting simile da automatizzare?**
👉 Commenta 'AI' → audit gratuito 15 min
📅 Prenota: [Calendly link]
🔗 Codice sorgente demo: github.com/andreafallavollita5-cmyk/agente-lead
