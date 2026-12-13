# Notion Template — Instagram Client Acquisition System
# Import this into Notion as a template (duplicate the page structure)

---
## DATABASE: Lead Tracker (Table View)
Properties:
Name | Title | Full name / Company
Role | Select | CEO, Founder, CTO, Operations Manager, Commercialista, E-commerce Manager, Marketing Director, Other
Company | Text | 
Industry | Select | E-commerce, Professional Services, Manufacturing, SaaS, Marketing Agency, Real Estate, Healthcare, Other
Size | Select | 1-10, 11-50, 51-200, 200+
Source | Select | Instagram DM, Instagram Comment, LinkedIn, Referral, Cold Outbound, Inbound (Reel)
Status | Select | New, Contacted, Reply Received, Call Booked, Call Done, Proposal Sent, Negotiation, Won, Lost
Pain Point | Long Text | What process wastes time? (extracted from DM/call)
Budget Range | Select | <1.5k, 1.5-3k, 3-5k, 5k+, Unknown
Next Action | Text | e.g., Send Calendly link, Follow up Friday, Send proposal v2
Next Action Date | Date | 
Value (EUR) | Number | Estimated deal size
Probability | Number (0-100) | 
Notes | Long Text | 
Created | Created Time | Auto
Last Contact | Last Edited Time | Auto

Views:
- Kanban by Status (main working view)
- Calendar by Next Action Date
- Pipeline by Source (grouped)
- Won Deals (filtered Status = Won)

---
## DATABASE: Content Calendar (Table View)
Properties:
Date | Date | Publish date
Day | Formula | formatDate(prop(Date), dddd)
Format | Select | Reel, Carousel, Story, Static Post, Live
Hook / Headline | Title | First 3 seconds / first slide
Topic | Select | Pain Point, Education, Case Study, Authority, Objection Handling, Behind Scenes, Q&A
CTA | Select | Comment AI, DM for Audit, Book Call, Link in Bio, Save for Later
Caption Draft | Long Text | 
Hashtags | Multi-select | From hashtag sets
Visual Asset | Files & Media | Reel / Carousel images
Status | Select | Idea, Draft, Ready, Scheduled, Published, Analyzed
Published URL | URL | 
Metrics (7d) | Long Text | Views, Watch Time, Shares, Comments, DMs, Profile Visits
Notes | Long Text | 

Views:
- Calendar View (by Date)
- Kanban by Status
- By Format (grouped)
- Published Only (filtered)

---
## DATABASE: Funnel Tracker (Table View)
Properties:
Week | Title | e.g., W1 Jan 2025
Profile Visits | Number | From Insights
Reel Views (Total) | Number | Sum of 3 reels
Reel Avg Watch % | Number | 
Comments AI | Number | 
DM Conversations Started | Number | 
Audit Calls Booked | Number | Calendly bookings
Audit Calls Completed | Number | 
Proposals Sent | Number | 
Deals Won | Number | 
Revenue (EUR) | Number | 
CPL (Cost Per Lead) | Formula | Time spent / DM Conversations
Conversion DM to Call | Formula | prop(Audit Calls Booked) / prop(DM Conversations Started) * 100
Conversion Call to Proposal | Formula | prop(Proposals Sent) / prop(Audit Calls Completed) * 100
Conversion Proposal to Won | Formula | prop(Deals Won) / prop(Proposals Sent) * 100

Views:
- Weekly Dashboard (main)
- Monthly Rollup (grouped by month)

---
## PAGE: DM Outbound System
Daily Target: 15 DMs/day (Mon-Fri) = 75/week
Search Strings (rotate daily):
1. titolare commercialista Milano
2. CEO e-commerce Italia
3. responsabile operations Milano
4. founder SaaS Italia
5. direttore marketing Milano
6. titolare studio Milano
7. e-commerce manager Italia

DM Template (Personalized -> Hook -> Audit -> Low-Friction Ask):
Ciao [Nome], ho visto che [specific detail: es. gestisci uno studio commercialista a Milano / sei CEO di un e-commerce]. 

Molti [role] con cui parlo perdono 10-15h/settimana su report, riconciliazione dati, email ripetitive — ore che potrebbero andare su strategia e clienti.

Ho sviluppato agenti AI che leggono i vostri dati, applicano le vostre regole e producono output pronti (report Excel, riepiloghi, controlli) mantenendo l'approvazione umana dove serve.

Se ti va, offro un audit gratuito di 15 min: guardiamo il processo che ti fa perdere più tempo e ti dico se e come si può automatizzare. Niente pitch, solo analisi concreta.

Ti interessa? Se sì, ti mando il link per prenotare (Calendly).

Objection Handling (quick replies):
Non ho budget -> L'audit è gratuito e senza impegno. Se non c'è ROI chiaro, lo diciamo entrambi e chiudiamo lì.
Già usiamo tool/software -> Ottimo. L'audit serve proprio a vedere se i tool attuali coprono il processo end-to-end o se ci sono gap manuali.
Non ho tempo -> Capisco. L'audit dura 15 min. Se dopo non vedi valore, hai perso solo 15 min.
Non siamo pronti per AI -> Non vendo AI, automatizzo processi. Se il processo è manuale e ripetitivo, si automatizza anche senza modelli complessi.
Mandami info via email -> Preferisco 15 min live: capisco il contesto, fai domande, io ti do risposta precisa. Più veloce per entrambi.

Tracking Sheet (duplicate per week):
Date | Target Profile | Search String Used | DM Sent | Replied | Call Booked | Notes
Lun | | | 15 | | | 
Mar | | | 15 | | | 
Mer | | | 15 | | | 
Gio | | | 15 | | | 
Ven | | | 15 | | | 
Totale | | | 75 | | | 

---
## PAGE: Call Script (15-min Audit -> Proposal)

Pre-Call (2 min prep)
- Check Lead Tracker: company, role, pain point from DM
- Open their website/LinkedIn for 30 sec context
- Have Calendly + Notion open

Call Flow (15 min)
1. Rapport & Frame (2 min)
Grazie per il tempo. Obiettivo: in 15 min capisco il tuo processo principale, vedo se c'è margine di automazione concreta, e se ha senso ti mando una proposta a scope fisso. Va bene?

2. Discovery (8 min) — Ask in order:
1. Qual è il processo che oggi ti (o al team) fa perdere più tempo? Descrivimelo step by step.
2. Quante ore/settimana ci vanno? Quante persone coinvolte?
3. Quali tool usate oggi? (Excel, CRM, ERP, email, fogli Google, software verticale)
4. Dove si rompe? (errori manuali, ritardi, dati non allineati, colli di bottiglia)
5. Cosa succede se non lo risolvi? (costo opportunità, clienti persi, stress team, compliance)
6. Hai già provato a automatizzare? Cosa ha funzionato / non ha funzionato?

3. Mirror & Qualify (3 min)
Riassumo: oggi [processo] richiede [X h/settimana] con [tool attuali], il collo di bottiglia è [pain point], e l'impatto è [costo/opportunità]. Giusto?
Se potessi ridurre quel processo del 60-80% mantenendo il controllo umano sui passaggi critici, quanto varrebbe per voi? (EUR o tempo)

4. Next Step (2 min)
- Se fit chiaro: Ha senso andare avanti. Ti mando una proposta a scope fisso (EUR 1.5-3k tipico, 50% anticipo, 2-3 settimane delivery). Ti mando il link Calendly per call di 30 min dove definiamo scope esatto e firmiamo?
- Se serve approfondimento: Mi serve un giorno per guardare i dati/processo più a fondo. Ti mando 2-3 domande via email, poi rifacciamo 15 min la prossima settimana?
- Se no fit: Onestamente, non vedo ROI chiaro per automazione ora. Meglio non farti perdere tempo. Se cambia qualcosa, riscrivimi.

Post-Call (immediate)
- Update Lead Tracker: Status -> Call Done, Next Action, Probability, Value
- If proposal: create Proposal Draft in Notion, send Calendly link for 30-min scope call
- If follow-up: schedule in Calendar, add questions to Lead Notes

---
## PAGE: Proposal Template (Fixed-Scope)

Structure (1-pager PDF / Notion page)
Header: Andrea AI | Automazione — Proposta per [Company]

1. Contesto (2-3 righe)
Automatizzare [processo specifico] per ridurre [X h/settimana] di lavoro manuale su [tool attuali].

2. Scope Fisso (bullet puntuali, no vago)
- Sviluppo agente AI / script Python per: [task 1], [task 2], [task 3]
- Integrazione con: [CRM/ERP/Email/Excel/API specifiche]
- Output: [report Excel automatico / dashboard / email automatica / file pronti]
- Controllo umano: [step di approvazione / validazione / supervisore]
- Testing: [dati sintetici / shadow mode 1 settimana / UAT con 2 utenti]

3. Timeline
- Settimana 1-2: Sviluppo core + integrazioni
- Settimana 3: Testing + UAT + consegna
- Totale: 2-3 settimane da firma

4. Investimento
- Totale: EUR[1.500-3.000] (scope fisso, no ore)
- 50% alla firma (EUR[X]), 50% a consegna (EUR[X])
- Include: 30 giorni supporto post-go-live, documentazione tecnica, handoff call

5. Prossimi step
1. Firmi proposta (risposta email Confermo va bene)
2. Bonifico 50% -> avvio sviluppo
3. Kick-off call 30 min (allineamento dati, accessi, regole)

6. Cosa NON è incluso (gestisce aspettative)
- Hosting / infrastruttura cloud (a carico cliente o consiglio separato)
- Modifiche scope >15% dopo firma (change order)
- Manutenzione oltre 30 giorni (canone opzionale EUR[X]/mese)

Footer: Validità 14 giorni. Domande? Rispondi a questa email o chiamami.

---
## PAGE: January 2025 Content Calendar (12 Posts)

Date | Day | Format | Hook / Headline | Topic | CTA | Notes
06/01 | Lun | Reel (clip) | 3 processi che ogni PMI automatizza a gennaio | Pain Point | Commenta AI | Ricicla best moments Reel 01-03
08/01 | Mer | Carousel | Chatbot vs Agente AI: la differenza che fa risparmiare 200h/anno | Education | Salva per dopo | Carousel 1
10/01 | Ven | Story + Poll | Quante ore/settimana il tuo team passa su Excel manuale? | Engagement | Vota + DM | Poll: <5h / 5-15h / 15-30h / 30h+
13/01 | Lun | Reel (new) | Ho automatizzato il reporting di un e-commerce: da 6h a 15min | Case Study | Commenta AI | Demo dati sintetici
15/01 | Mer | Carousel | 5 segnali che il tuo processo è pronto per l'automazione | Education | Salva per dopo | Carousel 2
17/01 | Ven | Story Q&A | Chiedimi qualsiasi cosa su automazioni, agenti AI, Python | Authority | Rispondo in DM | Raccogli domande per prossimi contenuti
20/01 | Lun | Reel (clip) | L'errore che fanno tutti: comprare tool prima di capire il processo | Objection Handling | Commenta AI | Clip da Reel 02
22/01 | Mer | Carousel | Case study: da foglio Excel condiviso a dashboard live | Case Study | Link in bio | Carousel 3 (Lead Agentic Platform)
24/01 | Ven | Story | Dietro le quinte: come progetto un agente AI | Behind Scenes | DM per audit | Screen recording veloce
27/01 | Lun | Reel (new) | Automatizzare non è togliere l'uomo: è togliere il lavoro noioso | Authority | Commenta AI | Talking head + B-roll
29/01 | Mer | Carousel | Quanto costa NON automatizzare? Il calcolo che nessun commerciale ti fa | Pain Point | Salva + DM | Calcolo ROI visivo
31/01 | Ven | Story + Link | Gennaio chiuso: 3 audit fatti, 2 proposte inviate. Febbraio? | Social Proof | Link in bio (Calendly) | Chiude mese, spinge call

Hashtag Sets (rotate):
- Set A: #automazioneaziendale #agentiai #intelligenzaartificiale #pmi #produttività
- Set B: #aiagents #businessautomation #digitaltransformation #processautomation #efficienzaoperativa
- Set C: #automazionepython #workflowautomation #aiconsulting #innovazione #pmiitaliane

---
## CAROUSEL 1: Chatbot vs Agente AI (8 slides)

Slide | Visual | Copy
1 (Cover) | Split screen: Chat bubble vs Gear/Cog icon | Chatbot vs Agente AI - La differenza che fa risparmiare 200h/anno al tuo team
2 | Text + icon | Un chatbot risponde. Tu fai una domanda -> lui risponde. Fine.
3 | Text + icon | Un agente AI agisce. Legge dati -> Applica regole -> Produce output -> Notifica umano se serve.
4 | Diagram: Data -> Rules -> Output -> Human Check | Il flusso agente: 1. Si connette ai tuoi dati (CRM, Excel, API, email) 2. Esegue le TUE regole operative 3. Genera: report, riepiloghi, controlli, documenti 4. Umano approva solo i passaggi critici
5 | Before/After comparison | Esempio concreto — Reporting vendite: PRIMA: 6h/settimana export CSV -> pulizia Excel -> pivot -> email DOPO: Agente gira ogni lunedì 07:00 -> report pronto in Slack/Email
6 | Icons: Clock, Brain, Shield | Cosa cambia per te: -80% tempo manuale, Zero errori da copia-incolla, Controllo umano dove serve davvero
7 | Text + your photo/icon | Non vendo AI. Automatizzo il TUO processo. Parto da cosa fai oggi, non dallo strumento di moda.
8 (CTA) | QR Calendly + Commenta AI | Vuoi vedere se il tuo processo si può automatizzare? Commenta AI -> ti scrivo in direct per audit gratuito 15 min. O prenota qui: [Calendly link]

---
## CAROUSEL 2: 5 Segnali che il tuo processo è pronto per l'automazione (7 slides)

Slide | Visual | Copy
1 (Cover) | Checklist icon + 5 segnali | 5 segnali che il tuo processo è pronto per l'automazione (e probabilmente lo stai già facendo a mano)
2 | #1 icon + example | 1. Si ripete uguale ogni settimana/giorno. Ogni lunedì estraggo i dati da X, li metto in Excel, mando email
3 | #2 icon + example | 2. Coinvolge copia-incolla tra tool diversi. CRM -> Excel -> Email -> ERP -> Fogli Google
4 | #3 icon + example | 3. Ha regole chiare (anche se non scritte). Se cliente > 10k -> flagga per approvazione direttore
5 | #4 icon + example | 4. Gli errori costano tempo o clienti. Dati sbagliati -> fattura errata -> reclamo -> rielaborazione
6 | #5 icon + example | 5. Qualcuno dice questo si potrebbe automatizzare ma non si fa mai. Il segnale più forte: il team lo sa, manca solo chi lo costruisce
7 (CTA) | Score visual: 3/5 = pronto | Fai il test: quanti ne spunti? 3 o più = il processo è maturo per l'automazione. Commenta AI per audit gratuito 15 min. O prenota: [Calendly link]

---
## CAROUSEL 3: Case Study: Da Excel a Dashboard Live (8 slides)

Slide | Visual | Copy
1 (Cover) | Before/After split | Case Study: Lead Reporting - Da foglio Excel condiviso -> Dashboard automatica + report per destinatario
2 | Problem icons | Il problema: 3 persone, 4h/settimana ciascuna. Dati da 5 fonti (CRM, Ads, Email, Web, Referral). Mapping manuale -> errori -> rielaborazione. Report diversi per: Sales, Marketing, Direction
3 | Solution diagram | La soluzione (Python + Streamlit): 1. Pipeline automatica: estrae -> normalizza -> valida 2. Regole di mapping configurabili (no hardcode) 3. Dashboard live con filtri periodo/team/canale 4. Report Excel automatici per ogni destinatario 5. Invio programmato (email/Slack) — approvazione umana opzionale
4 | Metrics boxes | Risultati: Da 12h/settimana totali -> 15 min (setup) + 0h ricorrenti. Zero errori di mapping da go-live. 4 report automatici / settimana consegnati puntuali. Team riallocato su analisi, non data entry
5 | Tech stack icons | Stack: Python (pandas, openpyxl), Streamlit, SMTP/Slack API, GitHub Actions (scheduling)
6 | Constraint callout | Vincoli rispettati: Dati sensibili mai usciti dall'ambiente. Approvazione umana su invii esterni. Regole modificabili da non-tecnici (config YAML)
7 | Your photo + text | Lo stesso schema si adatta a: Reporting commerciale / consolidamento dati / distribuzione periodica. Qualsiasi processo con: fonti multiple + regole + destinatari diversi
8 (CTA) | QR + Commenta AI | Hai un reporting simile da automatizzare? Commenta AI -> audit gratuito 15 min. Prenota: [Calendly link]. Codice sorgente demo: github.com/andreafallavollita5-cmyk/agente-lead

---
## LANDING PAGE: Andrea AI (No Surname — for Bio Link)

Create a simple 1-page site (GitHub Pages / Carrd / Notion public page) at andrea-ai-automazione.github.io or similar.

Structure:
Hero:
- Headline: Automatizzo i processi aziendali con agenti AI
- Sub: Meno lavoro ripetitivo. Più tempo per decidere.
- CTA Button: Prenota Audit Gratuito (15 min) -> Calendly
- Secondary: Scrivimi AI su Instagram -> @andrea.automazioni.ai

Cosa faccio (3 colonne):
1. Agenti AI personalizzati — Leggono dati, applicano regole, producono output (report, documenti, controlli). Con approvazione umana dove serve.
2. Automazioni Python & API — Integro CRM, ERP, Email, Fogli, Ads, Web. Pipeline end-to-end: estrazione -> validazione -> trasformazione -> consegna.
3. Reporting & Dashboard operative — Da fogli manuali a dashboard live + report automatici per ogni stakeholder. Su Streamlit, Power BI, Excel, Notion.

Case Study (1 in evidenza + Altri 5 nel portfolio):
- Lead Agentic Platform: 12h/settimana -> 0h ricorrenti, 4 report auto/settimana
- Link: Vedi tutti i case study -> (linka portfolio GitHub ma con parametro ?ref=andrea-ai per tracciare)

Come lavoro (4 step):
1. Audit 15 min (gratis) — Capiamo il processo, vediamo se c'è ROI
2. Proposta a scope fisso — EUR 1.5-3k, 2-3 settimane, 50% anticipo
3. Sviluppo + Test — Shadow mode, UAT, documentazione
4. Consegna + 30gg supporto — Handoff, training, aggiustamenti

Contatti:
- Instagram: @andrea.automazioni.ai (DM AI)
- Email: andreaai.automazioni@gmail.com (dedicata)
- Calendly: [link diretto]

Footer: Andrea AI | Automazione — P.IVA [tua] — Privacy / Cookie

---
## QUICK-START CHECKLIST (Do This Week)

Immediate (Today)
- Add portfolio link to Instagram bio -> Create landing page above OR use https://andreafallavollita.github.io/andrea-fallavollita-portfolio/?ref=ig-ai (track with UTM)
- Create free Calendly -> Audit Automazione 15 min -> Add to bio + DM template
- Build 3 Highlights on Instagram:
  - Casi studio (covers from reel covers)
  - Cosa automatizzo (icons: Report, Dashboard, Agenti, Integrazioni)
  - FAQ/Contatti (Calendly, Email, Come lavoro)

This Week (Mon-Fri)
- Launch outbound: 15 DMs/day using template -> Track in Notion Lead Tracker
- Set up Notion workspace with 3 databases above (duplicate this template)
- Design 3 Carousels in Canva using structures above -> Export PNG -> Schedule Wed/Fri
- Record 1 new Reel (Jan 13 slot): Ho automatizzato il reporting di un e-commerce: da 6h a 15min — use synthetic data, screen record dashboard

Ongoing (Daily)
- Reply to AI comments within 1 hour -> Move to DM
- Post Story daily (poll, behind scenes, Q&A, client win)
- Update Funnel Tracker every Friday
- Review metrics every 7 days -> Adjust hooks/topics

Month 1 Goal
- 300 DMs sent | 50+ conversations | 15+ audit calls | 8+ proposals | 3-5 deals @ EUR 1.5-3k
