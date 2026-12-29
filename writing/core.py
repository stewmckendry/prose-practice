import argparse, sys
from contextlib import redirect_stdout
from itertools import combinations
from slopometer import lexicon, score
from slopometer.core import rules as registry

__all__ = ['check', 'apply', 'rules']

def rules(name=None):
    """Return the check index as text, or one check's description, scope, weight and public vocabulary.

    Use a registered name such as `banned`. Unknown names raise `ValueError`.
    """
    if name is None: return '\n'.join(f'{k:20} {registry[k].__doc__}' for k in sorted(registry))
    if name not in registry: raise ValueError(f'Unknown rule {name!r}. Run "writing rules" to list checks.')
    rule = registry[name]
    rows = [f'Rule: {name}', rule.__doc__, f'Scope: {rule.level}', f'Base weight: {rule.weight}']
    words = getattr(lexicon, name) if name in lexicon.__all__ else None
    if isinstance(words, dict):
        rows += ['', 'Word or phrase                Suggestion']
        rows += [f'{word:30}{suggestion or "no suggestion"}' for word,suggestion in sorted(words.items())]
    return '\n'.join(rows)

def check(text):
    """Return feedback for a passage of any length, including zero-weight observations.

    Each finding shows the source line, rule, match, suggested wording if available and penalty.
    """
    result = score.score_text(text, min_words=0)
    if not result.words: return 'No prose to check'
    if not result.findings: return 'No matches in the scored prose.'
    lines, reports = text.split('\n'), []
    for f in result.findings:
        line = result.location(f)['line']
        reports.append(f"""Line {line}: {lines[line-1]}

  Rule:        {f.rule}
  Description: {registry[f.rule].__doc__}
  Match:       {f.text}
  Suggestion:  {f.suggestion or 'no suggestion'}
  Penalty:     {f.weight}""")
    return '\n\n'.join(reports)

def apply(text):
    """Return (draft, report) without writing files. The report lists (Finding, status) pairs in scoring order.

    APPLIED substitutes the suggestion literally. SKIPPED means no suggestion. CONFLICT leaves all overlapping replacements unchanged.
    """
    findings = score.score_text(text, min_words=0).findings
    edits = [f for f in findings if f.suggestion]
    conflicts = set()
    for a,b in combinations(edits, 2):
        if a.start < b.end and b.start < a.end: conflicts.update((a,b))
    for f in sorted(edits, key=lambda f: f.start, reverse=True):
        if f not in conflicts: text = text[:f.start] + f.suggestion + text[f.end:]
    def status(f):
        if f in conflicts: return 'CONFLICT'
        return 'APPLIED' if f.suggestion else 'SKIPPED'
    return text, [(f,status(f)) for f in findings]

def main():
    parser = argparse.ArgumentParser(description="Learn from Slopometer's local writing checks.")
    commands = parser.add_subparsers(dest='command', required=True)
    def command(name, description): return commands.add_parser(name, help=description, description=description)
    command('check', 'Explain findings in standard input, even for one sentence.')
    command('apply', 'Write the revised draft to standard output and the edit report to standard error.')
    lookup = command('rules', 'List checks or inspect one by name, including its public vocabulary.')
    lookup.add_argument('name', nargs='?', help='Rule name, such as banned')
    args = parser.parse_args()
    try:
        if args.command == 'rules': return print(rules(args.name))
        text = sys.stdin.read()
        if args.command == 'check': return print(check(text))
        # Slopometer prints its first model download notice to standard output.
        with redirect_stdout(sys.stderr): draft, report = apply(text)
    except Exception as e: parser.error(str(e))
    for f,status in report:
        change = f' -> {f.suggestion!r}' if status == 'APPLIED' else ''
        print(f'[{status}] {f.rule} {f.text!r}{change}', file=sys.stderr)
    sys.stdout.write(draft)
