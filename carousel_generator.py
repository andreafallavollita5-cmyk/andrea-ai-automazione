import json
import csv
from pathlib import Path

CAROUSEL_1 = {
    'title': 'Chatbot vs Agente AI',
    'subtitle': 'La differenza che fa risparmiare 200h/anno al tuo team',
    'slides': [
        {'num': 1, 'type': 'cover', 'headline': 'Chatbot vs Agente AI', 'body': 'La differenza che fa risparmiare 200h/anno al tuo team', 'visual': 'Split screen: Chat bubble vs Gear/Cog icon'},
        {'num': 2, 'type': 'content', 'headline': 'Un chatbot risponde', 'body': 'Tu fai una domanda -> lui risponde. Fine.', 'visual': 'Text + icon'},
        {'num': 3, 'type': 'content', 'headline': 'Un agente AI agisce', 'body': 'Legge dati -> Applica regole -> Produce output -> Notifica umano se serve', 'visual': 'Text + icon'},
        {'num': 4, 'type': 'diagram', 'headline': 'Il flusso agente', 'body': '1. Si connette ai tuoi dati (CRM, Excel, API, email) 2. Esegue le TUE regole operative 3. Genera: report, riepiloghi, controlli, documenti 4. Umano approva solo i passaggi critici', 'visual': 'Diagram: Data -> Rules -> Output -> Human Check'},
        {'num': 5, 'type': 'comparison', 'headline': 'Esempio concreto - Reporting vendite', 'body': 'PRIMA: 6h/settimana export CSV -> pulizia Excel -> pivot -> email | DOPO: Agente gira ogni lunedi 07:00 -> report pronto in Stack/Email', 'visual': 'Before/After comparison'},
        {'num': 6, 'type': 'benefits', 'headline': 'Cosa cambia per te', 'body': '-80% tempo manuale | Zero errori da copia-incolla | Controllo umano dove serve davvero', 'visual': 'Icons: Clock, Brain, Shield'},
        {'num': 7, 'type': 'authority', 'headline': 'Non vendo AI. Automizzo il TUO processo', 'body': 'Parto da cosa fai oggi, non dallo strumento di moda.', 'visual': 'Text + your photo/icon'},
        {'num': 8, 'type': 'cta', 'headline': 'Vuoi vedere se il tuo processo si puo automatizzare?', 'body': 'Commenta AI -> ti scrivo in direct for audit gratuito 15 min. O prenota qui: [Calendly link]', 'visual': 'QR Calendly + Commenta AI'}
    ]
}

CAROUSEL_2 = {
    'title': '5 Segnali che il tuo processo e pronto per lutomazione',
    'subtitle': 'E probabilmente lo stai gia facendo a mano',
    'slides': [
        {'num': 1, 'type': 'cover', 'headline': '5 segnali che il tuo processo e pronto per lutomazione', 'body': 'E probabilmente lo stai gia facendo a mano', 'visual': 'Checklist icon + 5 segnali'},
        {'num': 2, 'type': 'content', 'headline': '1. Si ripete uguale ogni settimana/giorno', 'body': 'Ogni lunedi estraggo i dati da X, li metto in Excel, mando email', 'visual': '#1 icon + example'},
        {'num': 3, 'type': 'content', 'headline': '2. Coinvolge copia-incolla tra tool diversi', 'body': 'CRM -> Excel -> Email -> ERP -> Fogli Google', 'visual': '#2 icon + example'},
        {'num': 4, 'type': 'content', 'headline': '3. Ha regole chiare (anche se non scritte)', 'body': 'Se cliente > 10k -> flagga per approvazione direttore', 'visual': '#3 icon + example'},
        {'num': 5, 'type': 'content', 'headline': '4. Gli errori costano tempo o clienti', 'body': 'Dati sbagliati -> fattura errata -> reclamo -> rielaborazione', 'visual': '#4 icon + example'},
        {'num': 6, 'type': 'content', 'headline': '5. Qualcuno dice questo si potrebbe automatizzare ma non si fa mai', 'body': 'Il segnale piu forte: il team lo sa, manca solo chi lo costruisce', 'visual': '#5 icon + example'},
        {'num': 7, 'type': 'cta', 'headline': 'Fai il test: quanti ne spunti? 3 o piu = il processo e maturo per lutomazione', 'body': 'Commenta AI per audit gratuito 15 min. O prenota: [Calendly link]', 'visual': 'Score visual: 3/5 = pronto'}
    ]
}

CAROUSEL_3 = {
    'title': 'Case Study: Da Excel a Dashboard Live',
    'subtitle': 'Lead Reporting - Da foglio Excel condiviso -> Dashboard automatica + report per destinatario',
    'slides': [
        {'num': 1, 'type': 'cover', 'headline': 'Case Study: Lead Reporting', 'body': 'Da foglio Excel condiviso -> Dashboard automatica + report per destinatario', 'visual': 'Before/After split'},
        {'num': 2, 'type': 'content', 'headline': 'Il problema', 'body': '3 persone, 4h/settimana ciascuna. Dati da 5 fonti (CRM, Ads, Email, Web, Referral). Mapping manuale -> errori -> rielaborazione. Report diversi per: Sales, Marketing, Direction', 'visual': 'Problem icons'},
        {'num': 3, 'type': 'diagram', 'headline': 'La soluzione (Python + Streamlit)', 'body': '1. Pipeline automatica: estrae -> normalizza -> valida 2. Regole di mapping configurabili (no hardcode) 3. Dashboard live con filtri periodo/team/canale 4. Report Excel automatici per ogni destinatario 5. Invio programmato (email/Slack) - approvazione umana opzionale', 'visual': 'Solution diagram'},
        {'num': 4, 'type': 'content', 'headline': 'Risultati', 'body': 'Da 12h/settimana totali -> 15 min (setup) + 0h ricorrenti. Zero errori di mapping da go-live. 4 report automatici / settimana consegnati puntuali. Team riallocato su analisi, non data entry', 'visual': 'Metrics boxes'},
        {'num': 5, 'type': 'content', 'headline': 'Stack tecnologico', 'body': 'Python (pandas, openpyxl), Streamlit, SMTP/Slack API, GitHub Actions (scheduling)', 'visual': 'Tech stack icons'},
        {'num': 6, 'type': 'content', 'headline': 'Vincoli rispettati', 'body': 'Dati sensibili mai usciti dallmbiente. Approvazione umana su invii esterni. Regole modificabili da non-tecnici (config YAML)', 'visual': 'Constraint callout'},
        {'num': 7, 'type': 'authority', 'headline': 'Lo stesso schema si adatta a', 'body': 'Reporting commerciale / consolidamento dati / distribuzione periodica. Qualsiasi processo con: fonti multiple + regole + destinatari diversi', 'visual': 'Your photo + text'},
        {'num': 8, 'type': 'cta', 'headline': 'Hai un reporting simile da automatizzare?', 'body': 'Commenta AI -> audit gratuito 15 min. Prenota: [Calendly link]. Codice sorgente demo: github.com/andreafallavollita5-cmyk/agente-lead', 'visual': 'QR + Commenta AI'}
    ]
}

CAROUSELS = [CAROUSEL_1, CAROUSEL_2, CAROUSEL_3]

def export_carousel(carousel, output_path):
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(['Slide', 'Type', 'Headline', 'Body', 'Visual'])
        for slide in carousel['slides']:
            writer.writerow([
                slide['num'],
                slide['type'],
                slide['headline'],
                slide['body'].replace('\n', ' | '),
                slide['visual']
            ])
    print('Exported {} slides to {}'.format(len(carousel['slides']), output_path))

def main():
    out_dir = Path(__file__).parent
    for i, carousel in enumerate(CAROUSELS, 1):
        output_path = out_dir / 'carousel_{}_canva.txt'.format(i)
        export_carousel(carousel, output_path)
    print('All carousels exported successfully!')

if __name__ == '__main__':
    main()
