import json
d = {}
d['title'] = '5 Segnali che il tuo processo e pronto per lutomazione'
d['subtitle'] = 'E probabilmente lo stai gia facendo a mano'
slides = []
slides.append({'num': 1, 'type': 'cover', 'headline': '5 segnali che il tuo processo e pronto per lutomazione', 'body': 'E probabilmente lo stai gia facendo a mano', 'visual': 'Checklist icon + 5 segnali'})
slides.append({'num': 2, 'type': 'content', 'headline': '1. Si ripete uguale ogni settimana/giorno', 'body': 'Ogni lunedi estraggo i dati da X, li metto in Excel, mando email', 'visual': '#1 icon + example'})
slides.append({'num': 3, 'type': 'content', 'headline': '2. Coinvolge copia-incolla tra tool diversi', 'body': 'CRM -> Excel -> Email -> ERP -> Fogli Google', 'visual': '#2 icon + example'})
slides.append({'num': 4, 'type': 'content', 'headline': '3. Ha regole chiare (anche se non scritte)', 'body': 'Se cliente > 10k -> flagga per approvazione direttore', 'visual': '#3 icon + example'})
slides.append({'num': 5, 'type': 'content', 'headline': '4. Gli errori costano tempo o clienti', 'body': 'Dati sbagliati -> fattura errata -> reclamo -> rielaborazione', 'visual': '#4 icon + example'})
slides.append({'num': 6, 'type': 'content', 'headline': '5. Qualcuno dice questo si potrebbe automatizzare ma non si fa mai', 'body': 'Il segnale piu forte: il team lo sa, manca solo chi lo costruisce', 'visual': '#5 icon + example'})
slides.append({'num': 7, 'type': 'cta', 'headline': 'Fai il test: quanti ne spunti? 3 o piu = il processo e maturo per lutomazione', 'body': 'Commenta AI per audit gratuito 15 min. O prenota: [Calendly link]', 'visual': 'Score visual: 3/5 = pronto'})
d['slides'] = slides
with open(r'C:\\Users\\andre\\Documents\\omniroute\\deliverables\\instagram-client-acquisition\\carousel2.json', 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print('Carousel 2 saved')
