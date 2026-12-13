import json
d = {}
d['title'] = 'Case Study: Da Excel a Dashboard Live'
d['subtitle'] = 'Lead Reporting - Da foglio Excel condiviso -> Dashboard automatica + report per destinatario'
slides = []
slides.append({'num': 1, 'type': 'cover', 'headline': 'Case Study: Lead Reporting', 'body': 'Da foglio Excel condiviso -> Dashboard automatica + report per destinatario', 'visual': 'Before/After split'})
slides.append({'num': 2, 'type': 'content', 'headline': 'Il problema', 'body': '3 persone, 4h/settimana ciascuna. Dati da 5 fonti (CRM, Ads, Email, Web, Referral). Mapping manuale -> errori -> rielaborazione. Report diversi per: Sales, Marketing, Direction', 'visual': 'Problem icons'})
slides.append({'num': 3, 'type': 'diagram', 'headline': 'La soluzione (Python + Streamlit)', 'body': '1. Pipeline automatica: estrae -> normalizza -> valida 2. Regole di mapping configurabili (no hardcode) 3. Dashboard live con filtri periodo/team/canale 4. Report Excel automatici per ogni destinatario 5. Invio programmato (email/Slack) - approvazione umana opzionale', 'visual': 'Solution diagram'})
slides.append({'num': 4, 'type': 'content', 'headline': 'Risultati', 'body': 'Da 12h/settimana totali -> 15 min (setup) + 0h ricorrenti. Zero errori di mapping da go-live. 4 report automatici / settimana consegnati puntuali. Team riallocato su analisi, non data entry', 'visual': 'Metrics boxes'})
slides.append({'num': 5, 'type': 'content', 'headline': 'Stack tecnologico', 'body': 'Python (pandas, openpyxl), Streamlit, SMTP/Slack API, GitHub Actions (scheduling)', 'visual': 'Tech stack icons'})
slides.append({'num': 6, 'type': 'content', 'headline': 'Vincoli rispettati', 'body': 'Dati sensibili mai usciti dallmbiente. Approvazione umana su invii esterni. Regole modificabili da non-tecnici (config YAML)', 'visual': 'Constraint callout'})
slides.append({'num': 7, 'type': 'authority', 'headline': 'Lo stesso schema si adatta a', 'body': 'Reporting commerciale / consolidamento dati / distribuzione periodica. Qualsiasi processo con: fonti multiple + regole + destinatari diversi', 'visual': 'Your photo + text'})
slides.append({'num': 8, 'type': 'cta', 'headline': 'Hai un reporting simile da automatizzare?', 'body': 'Commenta AI -> audit gratuito 15 min. Prenota: [Calendly link]. Codice sorgente demo: github.com/andreafallavollita5-cmyk/agente-lead', 'visual': 'QR + Commenta AI'})
d['slides'] = slides
with open(r'C:\\Users\\andre\\Documents\\omniroute\\deliverables\\instagram-client-acquisition\\carousel3.json', 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print('Carousel 3 saved')
