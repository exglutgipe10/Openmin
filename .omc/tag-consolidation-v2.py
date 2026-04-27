#!/usr/bin/env python3
"""
Tag Consolidation Script v2 - Enhanced
Handles inline tags format and encoding issues
"""

import re
import os
from pathlib import Path

# ============================================================
# MAPPING RULES
# ============================================================

# Synonym mapping (normalize to canonical tag)
SYNONYM_MAP = {
    # Synonyms -> canonical
    'marketing-digital': 'marketing',
    'marketing 4.0': 'marketing',
    'marketing-4.0': 'marketing',
    'automação': 'automacao',
    'automacoes': 'automacao',
    'copy': 'copywriting',
    'redacao': 'escrita',
    'comercial': 'vendas',
    'commercial': 'vendas',
    'suporte': 'atendimento',
    'recepção': 'atendimento',
    'inteligencia-artificial': 'ia',
    'artificial-intelligence': 'ia',
    'kpis': 'metricas',
    'analytics': 'metricas',
    'administracao': 'gestao',
    'operação': 'operacoes',
    'operações': 'operacoes',
    'processo': 'processos',
    'jornada-cliente': 'jornada',
    'jornada-consumidor': 'jornada',
    'jornada-do-consumidor': 'jornada',
    'funil-de-vendas': 'funil',
    'conversão': 'conversao',
    'integração': 'integracao',
    'atendimento-ao-cliente': 'atendimento',
    'experiencia-do-cliente': 'experiencia',
    'cx': 'experiencia',
    'email-marketing': 'nutricao',
    'avatar': 'persona',
    'cliente-ideal': 'icp',
    'oferta': 'produto',
    'planjamento-estrategico': 'planejamento',
    'escalabilidade': 'escala',
    'escalar': 'escala',
    'brand': 'marca',
    'reconhecimento': 'autoridade',
    'autoridade-digital': 'autoridade',
    'prospeção': 'prospeccao',
    'configuração': 'configuracao',
    'validação': 'validacao',
    'educação': 'educacao',
    'estratégia': 'estrategia',
    'visão': 'visao',
    'decisão': 'decisao',
    'comunicação': 'comunicacao',
    'relacionamento': 'relacionamento',
    'relacao': 'relacionamento',
    'percepção': 'percepcao',
    'diferenciação': 'diferenciacao',
    'engajamento': 'engajamento',
    'atenção': 'atencao',
    'gestão': 'gestao',
    'relação': 'relacao',
    'ação': 'acao',
    'evasão': 'evasao',
    'execução': 'execucao',
    'persistência': 'persistencia',
    'interação': 'interacao',
    'criação': 'criacao',
    'vendas': 'venda',
    'leads': 'lead',
    'funis': 'funil',
}

# Tags to completely remove
REMOVE_TAGS = {
    'importante',
    'flashcards',
    'resumo',
    'estudo',
    'introdução',
    'clippings',
}

# ============================================================
# NORMALIZATION FUNCTIONS
# ============================================================

def remove_accents(text: str) -> str:
    """Remove Portuguese accents"""
    accent_map = {
        'á': 'a', 'à': 'a', 'ã': 'a', 'â': 'a',
        'é': 'e', 'è': 'e', 'ê': 'e',
        'í': 'i', 'ì': 'i', 'î': 'i',
        'ó': 'o', 'ò': 'o', 'õ': 'o', 'ô': 'o',
        'ú': 'u', 'ù': 'u', 'û': 'u',
        'ç': 'c', 'Ç': 'c',
    }
    result = text
    for accented, plain in accent_map.items():
        result = result.replace(accented, plain)
        result = result.replace(accented.upper(), plain.upper())
    return result

def normalize_tag(tag: str) -> str:
    """Apply all normalization rules to a single tag"""
    original = tag.strip().strip('"\'')

    # Skip if empty
    if not original:
        return None

    # Convert to lowercase and remove accents
    tag_normalized = remove_accents(original.lower())

    # Check if should be removed
    if tag_normalized in REMOVE_TAGS:
        return '__REMOVE__'

    # Apply synonym mapping
    if tag_normalized in SYNONYM_MAP:
        tag_normalized = SYNONYM_MAP[tag_normalized]

    # Final kebab-case conversion (remove extra spaces, replace with -)
    tag_normalized = re.sub(r'\s+', '-', tag_normalized.strip())

    return tag_normalized

def build_new_tags_content(tags: list) -> str:
    """Build new tags block for frontmatter (multiline format)"""
    if not tags:
        return "tags: []"
    lines = ["tags:"]
    for tag in sorted(set(tags)):  # sorted + unique
        lines.append(f"  - {tag}")
    return "\n".join(lines)

def process_file(filepath: str) -> dict:
    """Process a single file and return changes made"""
    # Try multiple encodings
    encodings = ['utf-8-sig', 'utf-8', 'latin-1', 'cp1252']
    content = None

    for enc in encodings:
        try:
            with open(filepath, 'r', encoding=enc) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            continue

    if content is None:
        return {'status': 'error', 'message': 'Could not read file'}

    # Check for frontmatter
    if not content.startswith('---'):
        return {'status': 'no-frontmatter', 'changes': []}

    # Find frontmatter boundaries
    fm_match = re.match(r'^---\n(.*?)\n---(.*)$', content, re.DOTALL)
    if not fm_match:
        return {'status': 'no-closing', 'changes': []}

    fm_content = fm_match.group(1)
    body = fm_match.group(2)

    # Extract tags - try multiline format first, then inline
    original_tags = []
    tags_line_match = re.search(r'^tags:\s*\[(.*?)\]', fm_content, re.MULTILINE)
    tags_block_match = re.search(r'^tags:\s*\n((?:\s+-\s*.+\n)*)', fm_content, re.MULTILINE)

    if tags_block_match:
        original_tags = re.findall(r'^\s*-\s*(.+)$', tags_block_match.group(1), re.MULTILINE)
        tags_format = 'block'
    elif tags_line_match:
        inline_tags = tags_line_match.group(1)
        original_tags = [t.strip() for t in inline_tags.split(',') if t.strip()]
        tags_format = 'inline'
    else:
        return {'status': 'no-tags', 'changes': []}

    # Normalize all tags
    new_tags = []
    removed_tags = []
    for tag in original_tags:
        normalized = normalize_tag(tag)
        if normalized == '__REMOVE__':
            removed_tags.append(tag.strip())
        elif normalized:
            new_tags.append(normalized)

    if original_tags == new_tags:
        return {'status': 'no-change', 'changes': []}

    # Build new frontmatter
    new_tags_content = build_new_tags_content(new_tags)

    if tags_format == 'inline':
        new_fm_content = re.sub(r'^tags:\s*\[.*?\]', new_tags_content, fm_content, flags=re.MULTILINE)
    else:
        # Find and replace the tags block
        tags_block = tags_block_match.group(0)
        new_fm_content = fm_content.replace(tags_block, new_tags_content + '\n')

    # Reconstruct file
    new_content = f"---\n{new_fm_content}---\n{body}"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

    return {
        'status': 'modified',
        'changes': {
            'removed': removed_tags,
            'added': new_tags,
            'original': original_tags
        }
    }

def main():
    base_path = Path('E:/AI/Spartano/Openmind')

    directories = [
        base_path / 'raw' / 'Anotações',
        base_path / 'wiki' / 'concepts',
        base_path / 'wiki' / 'sources',
    ]

    stats = {
        'total': 0,
        'modified': 0,
        'no_tags': 0,
        'no_change': 0,
        'errors': 0,
        'removed_tags': [],
        'all_changes': []
    }

    for directory in directories:
        if not directory.exists():
            print(f"Directory not found: {directory}")
            continue

        print(f"\nProcessing: {directory}")
        print("=" * 50)

        for filepath in sorted(directory.rglob('*.md')):
            stats['total'] += 1
            try:
                result = process_file(str(filepath))

                if result['status'] == 'modified':
                    stats['modified'] += 1
                    rel_path = filepath.relative_to(base_path)
                    change = {
                        'file': str(rel_path),
                        'original': result['changes']['original'],
                        'new': result['changes']['added'],
                        'removed_tags': result['changes']['removed']
                    }
                    stats['all_changes'].append(change)
                    stats['removed_tags'].extend(result['changes']['removed'])

                    print(f"\n[M] {rel_path}")
                    print(f"    Original: {result['changes']['original']}")
                    print(f"    New:      {result['changes']['added']}")
                    if result['changes']['removed']:
                        print(f"    Removed:  {result['changes']['removed']}")

                elif result['status'] == 'no_tags':
                    stats['no_tags'] += 1
                elif result['status'] == 'no_change':
                    stats['no_change'] += 1
                elif result['status'] == 'error':
                    stats['errors'] += 1
                    print(f"[E] {filepath}: {result['message']}")

            except Exception as e:
                stats['errors'] += 1
                print(f"[E] {filepath}: {e}")

    # Summary
    print("\n" + "=" * 60)
    print("CONSOLIDATION SUMMARY")
    print("=" * 60)
    print(f"Total files processed: {stats['total']}")
    print(f"Modified: {stats['modified']}")
    print(f"No tags: {stats['no_tags']}")
    print(f"No change needed: {stats['no_change']}")
    print(f"Errors: {stats['errors']}")

    if stats['removed_tags']:
        from collections import Counter
        removed_counts = Counter(stats['removed_tags'])
        print(f"\nTags removed:")
        for tag, count in removed_counts.most_common():
            print(f"  - {tag}: {count}")

    return stats

if __name__ == '__main__':
    main()