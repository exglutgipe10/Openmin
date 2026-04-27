#!/usr/bin/env python3
"""Tag consolidation - Final run with full normalization"""
import re, unicodedata
from pathlib import Path

SYNONYM_MAP = {
    'marketing-digital':'marketing','marketing 4.0':'marketing','marketing-4.0':'marketing',
    'automação':'automacao','automacoes':'automacao','copy':'copywriting','redacao':'escrita',
    'comercial':'vendas','commercial':'vendas','suporte':'atendimento','recepção':'atendimento',
    'inteligencia-artificial':'ia','artificial-intelligence':'ia','kpis':'metricas','analytics':'metricas',
    'administracao':'gestao','operação':'operacoes','operações':'operacoes','processo':'processos',
    'jornada-cliente':'jornada','jornada-consumidor':'jornada','jornada-do-consumidor':'jornada',
    'funil-de-vendas':'funil','conversão':'conversao','integração':'integracao',
    'atendimento-ao-cliente':'atendimento','experiencia-do-cliente':'experiencia','cx':'experiencia',
    'email-marketing':'nutricao','avatar':'persona','cliente-ideal':'icp','oferta':'produto',
    'planjamento-estrategico':'planejamento','escalabilidade':'escala','escalar':'escala',
    'brand':'marca','reconhecimento':'autoridade','autoridade-digital':'autoridade',
    'prospeção':'prospeccao','configuração':'configuracao','validação':'validacao',
    'educação':'educacao','estratégia':'estrategia','visão':'visao','decisão':'decisao',
    'comunicação':'comunicacao','relacionamento':'relacionamento','relacao':'relacionamento',
    'percepção':'percepcao','diferenciação':'diferenciacao','engajamento':'engajamento',
    'atenção':'atencao','gestão':'gestao','ação':'acao','evasão':'evasao','execução':'execucao',
    'persistência':'persistencia','interação':'interacao','criação':'criacao',
    'vendas':'venda','leads':'lead','funis':'funil',
}
REMOVE_TAGS = {'importante','flashcards','resumo','estudo','introdução','clippings'}

def normalize(tag):
    t = tag.strip().strip('"\'')
    if not t: return None
    t = unicodedata.normalize('NFKD', t.lower())
    t = re.sub(r'[\u0300-\u036f]', '', t)
    if t in REMOVE_TAGS: return '__REMOVE__'
    if t in SYNONYM_MAP: t = SYNONYM_MAP[t]
    return re.sub(r'\s+', '-', t)

def fix_file(path):
    try:
        with open(path, 'r', encoding='utf-8-sig') as f: content = f.read()
    except:
        with open(path, 'r', encoding='latin-1') as f: content = f.read()

    if not content.startswith('---'): return None
    m = re.match(r'^---\n(.*?)\n---(.*)$', content, re.DOTALL)
    if not m: return None
    fm, body = m.group(1), m.group(2)

    # Block format
    bm = re.search(r'^tags:\s*\n((?:\s+-\s*.+\n)*)', fm, re.MULTILINE)
    # Inline format
    im = re.search(r'^tags:\s*\[(.*?)\]', fm, re.MULTILINE)

    if bm:
        original = re.findall(r'^\s*-\s*(.+)$', bm.group(1), re.MULTILINE)
        fmt = 'block'
    elif im:
        original = [x.strip() for x in re.split(r'[,\|]', im.group(1)) if x.strip()]
        fmt = 'inline'
    else:
        return None

    new_tags, removed = [], []
    for t in original:
        n = normalize(t)
        if n == '__REMOVE__': removed.append(t.strip())
        elif n: new_tags.append(n)

    if original == new_tags: return None

    sorted_tags = sorted(set(new_tags))
    new_block = "tags:\n  - " + "\n  - ".join(sorted_tags)

    if fmt == 'block':
        fm = fm.replace(bm.group(0), new_block)
    else:
        fm = fm.replace(im.group(0), new_block)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(f"---\n{fm}---\n{body}")

    return {'original': original, 'new': sorted_tags, 'removed': removed}

stats = {'total':0,'modified':0,'no_change':0,'errors':0,'removed':[]}
base = Path('E:/AI/Spartano/Openmind')

for dir_ in [base/'raw/Anotações', base/'wiki/concepts', base/'wiki/sources']:
    for fp in sorted(dir_.rglob('*.md')):
        stats['total'] += 1
        try:
            r = fix_file(fp)
            if r:
                stats['modified'] += 1
                stats['removed'].extend(r['removed'])
                print(f"[M] {fp.relative_to(base)}")
                print(f"    {r['original']} -> {r['new']}")
        except Exception as e:
            stats['errors'] += 1
            print(f"[E] {fp}: {e}")

from collections import Counter
print(f"\n{'='*60}")
print("CONSOLIDATION COMPLETE")
print('='*60)
print(f"Total: {stats['total']} | Modified: {stats['modified']} | Errors: {stats['errors']}")
if stats['removed']:
    print(f"Removed tags: {dict(Counter(stats['removed']))}")