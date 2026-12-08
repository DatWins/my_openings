#!/usr/bin/env python3
"""Parse a repertoire PGN file and output a JavaScript GAMES array."""
import sys, re

def parse_pgn(filename):
    games = []
    with open(filename, 'r') as f:
        content = f.read()

    # Split into games by looking for [Event patterns
    game_blocks = re.split(r'\n(?=\[Event )', content.strip())

    for block in game_blocks:
        if not block.strip():
            continue

        headers = {}
        for m in re.finditer(r'\[(\w+)\s+"([^"]*)"\]', block):
            headers[m.group(1)] = m.group(2)

        # Extract PGN moves (everything after the last header line)
        lines = block.strip().split('\n')
        pgn_lines = []
        in_pgn = False
        for line in lines:
            if line.startswith('['):
                in_pgn = False
                continue
            if line.strip():
                in_pgn = True
            if in_pgn:
                pgn_lines.append(line.strip())

        pgn = ' '.join(pgn_lines).strip()

        # Get chapter name for the event
        event = headers.get('Event', headers.get('ChapterName', ''))

        # Clean up the PGN - escape single quotes
        pgn = pgn.replace("'", "\\'")
        event = event.replace("'", "\\'")

        eco = headers.get('ECO', 'A06')
        date = headers.get('Date', '2026.12.06').split('.')[0]

        games.append({
            'event': event,
            'eco': eco,
            'date': date,
            'pgn': pgn
        })

    return games

def output_js(games):
    print("const GAMES = [")
    for i, g in enumerate(games):
        comma = ',' if i < len(games)-1 else ''
        print(f"    {{")
        print(f"      white: 'Repertoire', black: 'Opponent',")
        print(f"      event: '{g['event']}', date: '{g['date']}',")
        print(f"      eco: '{g['eco']}', opening: '{g['event']}',")
        print(f"      result: '*',")
        print(f"      pgn: '{g['pgn']}'")
        print(f"    }}{comma}")
    print("  ];")

if __name__ == '__main__':
    games = parse_pgn(sys.argv[1])
    output_js(games)
