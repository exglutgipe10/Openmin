"""
update_source_count.py
Popula source_count em todos os arquivos wiki baseado em backlinks [[...]]

Usage:
    python update_source_count.py

Autor: Backlog Quality v1.0
"""

import os
import re
import glob

WIKI_DIR = "wiki"


def count_backlinks(file_path: str, wiki_dir: str) -> int:
    """Conta quantos arquivos no wiki linkam para este arquivo."""
    if not os.path.exists(file_path):
        return 0

    # Extrair nome do arquivo sem extensão e path
    filename = os.path.splitext(os.path.basename(file_path))[0]

    # Criar padrão para buscar links para este arquivo
    # O link pode ser: [[nome-arquivo]], [[pasta/nome-arquivo]], etc.
    patterns = [
        rf"\[\[{re.escape(filename)}\]\]",
        rf"\[\[[^\]]*{re.escape(filename)}\]\]",  # link parcial
    ]

    count = 0
    wiki_files = glob.glob(f"{wiki_dir}/**/*.md", recursive=True)

    for wf in wiki_files:
        if wf == file_path:
            continue
        try:
            with open(wf, "r", encoding="utf-8") as f:
                content = f.read()
                for pattern in patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        count += 1
                        break  # contar só uma vez por arquivo
        except Exception as e:
            print(f"  [WARN] Erro lendo {wf}: {e}")
            continue

    return count


def update_source_count(file_path: str, count: int) -> bool:
    """Atualiza source_count no frontmatter do arquivo."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Verificar se tem frontmatter
        if not content.startswith("---"):
            return False

        # Extrair frontmatter
        parts = content.split("---", 2)
        if len(parts) < 3:
            return False

        frontmatter = parts[1]
        body = parts[2]

        # Verificar se source_count já existe
        if "source_count:" in frontmatter:
            # Substituir valor existente
            new_frontmatter = re.sub(
                r'source_count:\s*\d+',
                f'source_count: {count}',
                frontmatter
            )
        else:
            # Adicionar novo campo (depois de date_updated ou status)
            new_frontmatter = frontmatter.rstrip()
            # Adicionar antes de tags: se existir, ou no final do frontmatter
            if "tags:" in new_frontmatter:
                new_frontmatter = new_frontmatter.replace(
                    "tags:",
                    f"source_count: {count}\ntags:"
                )
            else:
                new_frontmatter += f"\nsource_count: {count}"

        new_content = f"---\n{new_frontmatter}\n---{body}"

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)

        return True
    except Exception as e:
        print(f"  [WARN] Erro atualizando {file_path}: {e}")
        return False


def main():
    print("[BACKLOG] Update source_count em arquivos wiki")
    print("=" * 60)

    wiki_files = glob.glob(f"{WIKI_DIR}/**/*.md", recursive=True)
    total = len(wiki_files)

    print(f"[BACKLOG] Processando {total} arquivos...")

    updated = 0
    errors = 0

    for i, filepath in enumerate(wiki_files):
        if (i + 1) % 50 == 0:
            print(f"[PROGRESS] {i+1}/{total} arquivos processados")

        count = count_backlinks(filepath, WIKI_DIR)
        if update_source_count(filepath, count):
            if count > 0:
                print(f"  [{i+1}/{total}] {os.path.basename(filepath)}: {count} backlinks")
            updated += 1
        else:
            errors += 1

    print("=" * 60)
    print(f"[COMPLETE] {updated} arquivos atualizados, {errors} erros")
    print(f"[SUMMARY] Total: {total} | Com backlinks: {updated - errors}")


if __name__ == "__main__":
    main()