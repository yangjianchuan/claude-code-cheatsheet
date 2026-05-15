#!/usr/bin/env python3
import re
import sys
from datetime import date
from pathlib import Path


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('claude-code-cheatsheet.md')
    errors: list[str] = []
    warnings: list[str] = []

    if not target.exists():
        print(f'ERROR: file not found: {target}', file=sys.stderr)
        return 1

    text = target.read_text(encoding='utf-8')
    lines = text.splitlines()

    if not lines or lines[0].strip() != '# Claude Code Cheat Sheet / Claude Code 速查表':
        errors.append('unexpected or missing document title')

    if text.count('```') % 2 != 0:
        errors.append('unbalanced fenced code blocks')

    if 'TODO' in text or '[TODO' in text:
        errors.append('TODO marker found in cheatsheet')

    date_match = re.search(
        r'^> Updated against official docs / 已按官方文档校对更新: (\d{4}-\d{2}-\d{2})$',
        text,
        re.MULTILINE,
    )
    if not date_match:
        errors.append('missing official-docs update date line')
    else:
        try:
            updated = date.fromisoformat(date_match.group(1))
            if updated > date.today():
                errors.append('official-docs update date is in the future')
        except ValueError:
            errors.append('official-docs update date is not ISO YYYY-MM-DD')

    top_sections: list[int] = []
    non_bilingual_top_sections: list[str] = []
    for line in lines:
        match = re.match(r'^# (\d+)\.\s+(.+)$', line)
        if not match:
            continue
        top_sections.append(int(match.group(1)))
        if ' / ' not in match.group(2):
            non_bilingual_top_sections.append(line)

    if top_sections:
        expected = list(range(1, max(top_sections) + 1))
        if top_sections != expected:
            errors.append(f'top-level numbered sections are not sequential: {top_sections}')
    else:
        errors.append('no top-level numbered sections found')

    if non_bilingual_top_sections:
        warnings.append('top-level sections without bilingual separator: ' + '; '.join(non_bilingual_top_sections))

    required_phrases = [
        '## Overview / 文档说明',
        '# 15. Official Sources / 官方来源',
        '# 16. Change Notes / 本次整理说明',
        '**命令保持英文**',
    ]
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f'missing required phrase: {phrase}')

    if 'code.claude.com/docs/' not in text:
        warnings.append('no code.claude.com documentation source found')

    for warning in warnings:
        print(f'WARNING: {warning}')

    if errors:
        for error in errors:
            print(f'ERROR: {error}', file=sys.stderr)
        return 1

    print(f'OK: {target} passed cheatsheet structure checks')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
