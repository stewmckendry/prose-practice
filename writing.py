import argparse, sys
from slopometer import lexicon, score
from slopometer.core import rules as registry

def rules(name=None):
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

def main():
    parser = argparse.ArgumentParser(description="Learn from Slopometer's local writing checks.")
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='Explain findings in standard input')
    commands.add_parser('apply', help='Revise standard input and report edits on standard error')
    lookup = commands.add_parser('rules', help='List checks or inspect one by name')
    lookup.add_argument('name', nargs='?', help='Rule name, such as banned')
    args = parser.parse_args()
    try:
        if args.command == 'rules': return print(rules(args.name))
        if args.command == 'check': return print(check(sys.stdin.read()))
    except Exception as e: parser.error(str(e))
    parser.error(f'{args.command} is not implemented yet')
