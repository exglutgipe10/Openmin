#!/usr/bin/env python3
"""
Tag Consolidation Script v3 - Final
Handles all tag formats with proper encoding
"""

import re
import os
from pathlib import Path

# ============================================================
# MAPPING RULES
# ============================================================

# Synonym mapping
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
    'importante', 'flashcards', 'resumo', 'estudo', 'introdução', 'clippings'
}

# ============================================================
# NORMALIZATION FUNCTIONS
# ============================================================

def normalize_tag(tag: str) -> str:
    """Apply all normalization rules to a single tag"""
    original = tag.strip().strip('"\'')
    if not original:
        return None

    # Convert to lowercase
    tag_lower = original.lower()

    # Remove accents (handle both UTF-8 and Latin-1 encoded text)
    tag_normalized = remove_accents_flexible(tag_lower)

    # Check if should be removed
    if tag_normalized in REMOVE_TAGS:
        return '__REMOVE__'

    # Apply synonym mapping
    if tag_normalized in SYNONYM_MAP:
        tag_normalized = SYNONYM_MAP[tag_normalized]

    # Final kebab-case
    tag_normalized = re.sub(r'\s+', '-', tag_normalized.strip())

    return tag_normalized

def remove_accents_flexible(text: str) -> str:
    """Remove Portuguese accents, handles both UTF-8 and Latin-1 input"""
    # First normalize Unicode
    import unicodedata
    text = unicodedata.normalize('NFKD', text)
    # Remove combining characters
    text = re.sub(r'[\u0300-\u036f]', '', text)
    return text

def build_new_tags_content(tags: list) -> str:
    """Build new tags block (multiline format)"""
    if not tags:
        return "tags: []"
    lines = ["tags:"]
    for tag in sorted(set(tags)):
        lines.append(f"  - {tag}")
    return "\n".join(lines)

def process_file(filepath: str) -> dict:
    """Process a single file"""
    # Read with UTF-8 first, fallback to latin-1
    content = None
    encoding_used = None

    for enc in ['utf-8-sig', 'utf-8']:
        try:
            with open(filepath, 'r', encoding=enc) as f:
                content = f.read()
            encoding_used = enc
            break
        except UnicodeDecodeError:
            continue

    if content is None:
        # Try reading as binary and decode
        try:
            with open(filepath, 'rb') as f:
                raw = f.read()
            content = raw.decode('latin-1', errors='replace')
            encoding_used = 'latin-1-replace'
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

    if not content.startswith('---'):
        return {'status': 'no-frontmatter', 'changes': []}

    # Find frontmatter
    fm_match = re.match(r'^---\n(.*?)\n---(.*)$', content, re.DOTALL)
    if not fm_match:
        return {'status': 'no-closing', 'changes': []}

    fm_content = fm_match.group(1)
    body = fm_match.group(2)

    # Extract tags - three formats:
    # 1. Inline: tags: [a, b, c]
    # 2. Block multiline: tags:\n  - a\n  - b
    # 3. Inline block: tags: [a, b, c] (some use this)

    original_tags = []
    tags_format = None

    # Try block format first
    tags_block_match = re.search(r'^tags:\s*\n((?:\s+-\s*.+\n)*)', fm_content, re.MULTILINE)
    if tags_block_match:
        original_tags = re.findall(r'^\s*-\s*(.+)$', tags_block_match.group(1), re.MULTILINE)
        tags_format = 'block'
    else:
        # Try inline format
        tags_line_match = re.search(r'^tags:\s*\[(.*?)\]', fm_content, re.MULTILINE)
        if tags_line_match:
            inline = tags_line_match.group(1)
            original_tags = [t.strip() for t in re.split(r'[,\|]', inline) if t.strip()]
            tags_format = 'inline'

    if not original_tags:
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

    if tags_format == 'block':
        tags_block = tags_block_match.group(0)
        new_fm_content = fm_content.replace(tags_block, new_tags_content + '\n')
    else:
        # Inline
        tags_line = re.search(r'^tags:\s*\[.*?\]', fm_content).group(0)
        new_fm_content = fm_content.replace(tags_line, new_tags_content)

    # Reconstruct
    new_content = f"---\n{new_fm_content}---\n{body}"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

    return {
        'status': 'modified',
        'changes': {
            'removed': removed_tags,
            'added': new_tags,
            'original': original_tags,
            'encoding': encoding_used
        }
    }

def main():
    base_path = Path('E:/AI/Spartano/Openmind')

    directories = [
        base_path / 'raw' / 'Anotações',
        base_path / 'wiki' / 'concepts',
        base_path / 'wiki' / 'sources',
    ]

    stats = {'total': 0, 'modified': 0, 'no_tags': 0, 'no_change': 0, 'errors': 0,
             'removed_tags': [], 'all_changes': []}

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
                    if result['changes'].get('encoding'):
                        print(f"    (enc: {result['changes']['encoding']})")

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
    print("FINAL CONSOLIDATION SUMMARY")
    print("=" * 60)
    print(f"Total files processed: {stats['total']}")
    print(f"Modified: {stats['modified']}")
    print(f"No tags found: {stats['no_tags']}")
    print(f"No change needed: {stats['no_change']}")
    print(f"Errors: {stats['errors']}")

    if stats['removed_tags']:
        from collections import Counter
        removed_counts = Counter(stats['removed_tags'])
        print(f"\nTags removed (by original name):")
        for tag, count in removed_counts.most_common():
            print(f"  - {tag}: {count}")

    return stats

if __name__ == '__main__':
    main()