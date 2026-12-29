import argparse
from slopometer import lexicon
from slopometer.core import rules as registry
from slopometer import score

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

def main():
    parser = argparse.ArgumentParser(description="Learn from Slopometer's local writing checks.")
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='Explain findings in standard input')
    commands.add_parser('apply', help='Revise standard input and report edits on standard error')
    lookup = commands.add_parser('rules', help='List checks or inspect one by name')
    lookup.add_argument('name', nargs='?', help='Rule name, such as banned')
    args = parser.parse_args()
    if args.command == 'rules':
        try: return print(rules(args.name))
        except ValueError as e: parser.error(str(e))
    parser.error(f'{args.command} is not implemented yet')
