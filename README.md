# Instagram Client Acquisition System - Deliverables

## Panoramica
Sistema completo per acquisire clienti B2B tramite Instagram (@andrea.automazioni.ai) per servizi di automazione aziendale con agenti AI, Python, API integration, reporting.

**Target:** Imprenditori, CEO, Operations Manager, Commercialisti, E-commerce Manager (PMI italiane)
**Obiettivo:** 1.5-3k per progetto, 50% anticipo, 2-3 settimane delivery
**Budget ads:** 0 (100% organic + outbound DM)

---

## File inclusi

### 1. NOTION_TEMPLATE.md (17.9 KB)
Template completo Notion - Duplica in nuovo workspace Notion
- 3 Database: Lead Tracker, Content Calendar, Funnel Tracker
- 4 Pagine operative: DM Outbound System, Call Script, Proposal Template, Gennaio Content Calendar
- 3 Carousel strutturati (slide-by-slide con copy + visual)
- Landing page structure per bio link
- Quick-start checklist prioritaria

### 2. landing-page.html / index.html (12.2 KB) - LIVE SU GITHUB PAGES
Pagina bio link Andrea AI (no cognome) - Deploy confermato:
- **URL live: https://andreafallavollita5-cmyk.github.io/andrea-ai-automazione/**
- GitHub Pages enabled su repository andrea-ai-automazione (master branch, / root)
- Include: Hero, 3 servizi, Case study Lead Agentic Platform, Process 4-step, Contatti, Footer
- Calendly placeholder: https://calendly.com/andrea-ai-automazione/audit-15min

### 3. carousel_generator.py - FUNZIONANTE
Genera file TSV pronti per copy-paste in Canva:
- Esegui: py -3 carousel_generator.py
- Output: carousel_1_canva.txt, carousel_2_canva.txt, carousel_3_canva.txt
- Colonne: Slide, Type, Headline, Body, Visual

### 4. carousel-1-chatbot-vs-agente.md (1.7 KB)
Carousel 1 (8 slide): Chatbot vs Agente AI: la differenza che fa risparmiare 200h/anno
- Cover, Chatbot vs Agente, Flusso agente, Esempio reporting, Benefici, Authority, CTA

### 5. carousel-2-5-segnali.md (1.5 KB)
Carousel 2 (7 slide): 5 segnali che il tuo processo e pronto per lutomazione
- Cover, 5 segnali (ripetizione, copia-incolla, regole, errori, team lo sa), CTA con score 3/5

### 6. carousel-3-case-study.md (2.3 KB)
Carousel 3 (8 slide): Case Study: Da Excel a Dashboard Live
- Cover PRIMA/DOPO, Problema (12h/set, 5 fonti), Soluzione Python+Streamlit, Risultati (4 metriche), Stack, Vincoli, Applicabilita, CTA

### 7. CANVA_DESIGN_GUIDE.md - COMPLETATO
Guida design Canva completa (colori, font, layout per tutti e 3 i carousel)
- Palette: #020617, #F8FAFC, #94A3B8, #00F5FF
- Font: Inter (ExtraBold/Bold/Medium/Regular)
- Layout slide-by-slide per export PNG 1080x1080
- Note specifiche per ogni carousel

### 8. dm_tracking_weekly.csv (0.6 KB) - PULITO
Tracking outbound DM - 15 DM/giorno, 75/settimana
- 7 search strings rotanti (commercialista, CEO e-commerce, operations, SaaS, marketing, studio, e-commerce manager)
- Colonne: Data, Target, Search String, DM Sent, Replied, Call Booked, Notes
- Template pulito senza dati di test

### 9. dm_tracker.py - FUNZIONANTE
Tool Python per gestione tracking DM:
- py -3 dm_tracker.py status - riepilogo settimana
- py -3 dm_tracker.py next - prossimo search string
- py -3 dm_tracker.py log --sent 15 --target Nome --search stringa --notes ...
- py -3 dm_tracker.py export-notion - esporta CSV per import Notion

### 10. QUICKSTART_CHECKLIST.md (4.4 KB)
Checklist operativa giorno per giorno
- Oggi: Calendly, Landing page, Bio Instagram, 3 Highlights, Notion setup, Primi 15 DM
- Questa settimana: 3 Carousel Canva, 1 Reel nuovo, Story Q&A
- Daily: Rispondi AI in 1h, 15 DM, 1 Story, Update Notion
- Venerdi: Funnel Tracker, Review metriche 7gg
- Mese 1 KPI: 300 DM, 50+ conv, 15+ call, 8+ proposte, 3-5 deal

### 11. reel_captions_january.md (3.3 KB)
Caption per 3 Reel Gennaio 2025
- Reel 04 (13/01): Ho automatizzato reporting e-commerce: 6h -> 15min
- Reel 05 (20/01): Clip Errore: tool prima del processo
- Reel 06 (27/01): Automatizzare non e togliere l uomo
- 5 Hashtag set rotazione (A/B/C/D/E)

### 12. DM_SCRIPTS.md — Script DM pronti da copiare
- 5 aperture per target (commercialisti, CEO e-commerce, Operations, founder SaaS, marketing)
- Follow-up a 48h, domande di qualificazione, chiusura call
- Risposte pronte alle obiezioni (prezzo, tempo, "ci penso", "uso già ChatGPT")

### 13. STORIES_HIGHLIGHTS_PACK.md — Stories e Highlights già scritte
- Testi completi per le 3 Highlights: Casi Studio / Cosa Automatizzo / FAQ-Contatti
- Sequenza Stories settimanale Lun-Ven (behind the scenes, tip, poll, client win, Q&A+CTA)
- Script di registrazione Reel 04/05/06 con hook e chiusura

### 14. AUDIT_CALL_SCRIPT.md + PROPOSAL_TEMPLATE.md — Chiusura vendite
- Script minuto-per-minuto della call audit da 15 min (setting, 5 domande, diagnosi, chiusura)
- Template proposta commerciale: problema, soluzione, scope, prezzo €1.500-3.000 (50% anticipato), validità 14 giorni

### 15. CLIENT_ONBOARDING_CHECKLIST.md + booking-confirmed.html — Post-vendita
- Checklist post-firma: anticipo verificato, kickoff entro 48h, primo output entro 7 giorni, consegna 2-3 settimane
- Pagina "Audit prenotato" da impostare come thank-you page in Calendly

---

## Asset esistenti (gia pronti in ../outputs/Andrea_AI_Instagram/)
- reel_01_automazione.mp4 + cover_01.png - PUBBLICATO 13/12
- reel_02_chatbot_o_agente.mp4 + cover_02.png - PROGRAMMATO 16/12 18:30
- reel_03_soluzioni_concrete.mp4 + cover_03.png - PROGRAMMATO 19/12 11:00
- profilo_A_monogramma.png / profilo_B_volto.png - Profile pics

---

## Prossimi step immediati (FARE OGGI)

1. Calendly -> Crea Audit Automazione 15 min gratis -> aggiorna link in landing page se diverso
2. Bio Instagram -> Aggiorna con link live: https://andreafallavollita5-cmyk.github.io/andrea-ai-automazione/
3. Highlights -> Crea 3 (Casi studio, Cosa automatizzo, FAQ/Contatti) usando cover reel
4. Notion -> Nuovo workspace, importa NOTION_TEMPLATE.md
5. Outbound -> 15 DM oggi con search titolare commercialista Milano (logga con dm_tracker.py)
6. Canva -> Crea Carousel 1 (8 slide) per mercoledi usando carousel_1_canva.txt + CANVA_DESIGN_GUIDE.md

---

## Verifica deploy landing page
curl -I https://andreafallavollita5-cmyk.github.io/andrea-ai-automazione/
# HTTP 200 confermato

---

## Contatti operativi
- Instagram: @andrea.automazioni.ai
- Calendly: https://calendly.com/andrea-ai-automazione/audit-15min
- Email: andreaai.automazioni@gmail.com
- Portfolio: https://andreafallavollita.github.io/andrea-fallavollita-portfolio/
- GitHub demo: https://github.com/andreafallavollita5-cmyk/agente-lead

---

## Regole di riserbo (OBBLIGATORIE)
- MAI cognome, email personale, telefono, QR portfolio personale
- MAI nominare datore di lavoro o clienti reali
- MAI collegare Facebook/LinkedIn personali
- Contatti SOLO via commenti AI e DM Instagram
- Password e codici: li inserisci SEMPRE tu
