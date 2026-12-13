import json
import csv
from pathlib import Path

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

out_dir = Path(__file__).parent
for i in range(1, 4):
    with open(out_dir / 'carousel{}.json'.format(i), 'r', encoding='utf-8') as f:
        carousel = json.load(f)
    export_carousel(carousel, out_dir / 'carousel_{}_canva.txt'.format(i))
print('All carousels exported successfully!')
