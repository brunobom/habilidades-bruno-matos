"""Gera a planilha (CSV) de upload em massa do Google Ads para uma campanha de Pesquisa.

Uso: python3 gerar_planilha_google_ads.py dados.json saida.csv

dados.json (exemplo):
{
  "conta": "841-211-6668",
  "campanha": "FizzClean - AU - CPA US$60",
  "orcamento": "35.00",
  "cpa_desejado": "42.00",
  "idioma": "en",
  "local": "Australia",
  "grupo": "FizzClean",
  "url_final": "https://fizzclean.seudominio.com/",
  "caminho1": "FizzClean",
  "caminho2": "Toilet",
  "palavras_chave": ["fizzclean toilet cleaning foam", "fizzclean toilet", "fizzclean"],
  "titulos": ["...15 títulos, os 6 primeiros ficam fixados na posição 1..."],
  "descricoes": ["...4 descrições..."]
}

A campanha sai sempre PAUSADA, só na Rede de Pesquisa, com Maximizar conversões
e CPA desejado (70% da comissão, na moeda da conta) e correspondência de frase. Sitelinks, frases de destaque, promoção e preço não
entram pela planilha: são ligados depois, editando o anúncio.
"""
import csv
import json
import sys

CABECALHO = [
    'Row Type', 'Action', 'Campaign status', 'Customer ID', 'Campaign ID', 'Campaign',
    'Campaign type', 'Networks', 'Budget', 'Delivery method', 'Budget type',
    'Bid strategy type', 'Bid strategy', 'Campaign start date', 'Campaign end date',
    'Language', 'Location', 'Exclusion', 'Brand inclusions', 'Brand exclusions', 'Devices',
    'Label', 'Target CPA', 'Target ROAS', 'Display URL option', 'Website description',
    'Target Impression Share', 'Max CPC Bid Limit for Target IS', 'Location Goal for Target IS',
    'Tracking template', 'Final URL suffix', 'Custom parameter', 'Inventory type',
    'Campaign subtype', 'Video ad formats', 'EU political ads', 'Ad group status',
    'Ad group ID', 'Ad group', 'Ad group type', 'Ad rotation', 'Default max. CPC', 'CPC%',
    'Max. CPM', 'Max. CPV', 'Target CPM', 'TrueView target CPV', 'Keyword status',
    'Keyword ID', 'Keyword', 'Type', 'Final URL', 'Mobile final URL', 'Ad status', 'Ad ID',
    'Ad type',
] + [f'Headline {i}' for i in range(1, 16)] + [f'Description {i}' for i in range(1, 5)] \
  + [f'Headline {i} position' for i in range(1, 16)] \
  + [f'Description {i} position' for i in range(1, 5)] + ['Path 1', 'Path 2']

FIXADOS = 6


def conferir(d):
    erros = []
    if len(d['titulos']) != 15:
        erros.append(f"precisa de 15 títulos (tem {len(d['titulos'])})")
    if len(d['descricoes']) != 4:
        erros.append(f"precisa de 4 descrições (tem {len(d['descricoes'])})")
    erros += [f'título com mais de 30 caracteres: {t}' for t in d['titulos'] if len(t) > 30]
    erros += [f'descrição com mais de 90 caracteres: {t}' for t in d['descricoes'] if len(t) > 90]
    erros += [f'caminho com mais de 15 caracteres: {c}'
              for c in (d.get('caminho1', ''), d.get('caminho2', '')) if len(c) > 15]
    try:
        if float(str(d.get('cpa_desejado', '')).replace(',', '.')) <= 0:
            raise ValueError
    except ValueError:
        erros.append('falta o cpa_desejado (70% da comissão, na moeda da conta)')
    if erros:
        sys.exit('Corrigir antes de subir:\n- ' + '\n- '.join(erros))


def main(entrada, saida):
    d = json.load(open(entrada, encoding='utf-8'))
    conferir(d)
    base = {'Action': 'Add', 'Customer ID': d['conta'], 'Campaign': d['campanha']}
    linhas = [
        {**base, 'Row Type': 'Campaign', 'Campaign status': 'Paused', 'Campaign type': 'Search',
         'Networks': 'Google search', 'Budget': d['orcamento'], 'Budget type': 'Daily',
         'Bid strategy type': 'Maximize Conversions',
         'Target CPA': str(d['cpa_desejado']).replace(',', '.'), 'Language': d['idioma'],
         'Location': d['local'], 'EU political ads': 'No'},
        {**base, 'Row Type': 'Ad group', 'Ad group status': 'Enabled', 'Ad group': d['grupo']},
    ]
    for k in d['palavras_chave']:
        linhas.append({**base, 'Row Type': 'Keyword', 'Keyword status': 'Enabled',
                       'Ad group': d['grupo'], 'Keyword': k, 'Type': 'Phrase match'})
    anuncio = {**base, 'Row Type': 'Ad', 'Ad status': 'Enabled', 'Ad group': d['grupo'],
               'Ad type': 'Responsive search ad', 'Final URL': d['url_final'],
               'Path 1': d.get('caminho1', ''), 'Path 2': d.get('caminho2', '')}
    for i, t in enumerate(d['titulos'], 1):
        anuncio[f'Headline {i}'] = t
        if i <= FIXADOS:
            anuncio[f'Headline {i} position'] = '1'
    for i, t in enumerate(d['descricoes'], 1):
        anuncio[f'Description {i}'] = t
    linhas.append(anuncio)
    with open(saida, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=CABECALHO)
        w.writeheader()
        w.writerows(linhas)
    print(f'Planilha pronta: {saida} ({len(linhas)} linhas)')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
