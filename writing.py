import argparse

def main():
    parser = argparse.ArgumentParser(description="Learn from Slopometer's local writing checks.")
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check', help='Explain findings in standard input')
    commands.add_parser('apply', help='Revise standard input and report edits on standard error')
    lookup = commands.add_parser('rules', help='List checks or inspect one by name')
    lookup.add_argument('name', nargs='?', help='Rule name, such as banned')
    args = parser.parse_args()
    parser.error(f'{args.command} is not implemented yet')
