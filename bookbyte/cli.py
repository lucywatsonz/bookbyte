#!/usr/bin/env python3
import json, sys, os, argparse, datetime
DB_PATH = os.environ.get('BOOKBYTE_DB', os.path.expanduser('~/.bookbyte.json'))

SCHEMA = { 'reading': [], 'finished': [], 'wishlist': [] }

def load():
    if not os.path.exists(DB_PATH):
        return dict(SCHEMA)
    with open(DB_PATH,'r') as f:
        return json.load(f)

def save(db):
    with open(DB_PATH,'w') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)

def now():
    return datetime.datetime.now().isoformat(timespec='seconds')

def add(db, shelf, title, author=None, note=None):
    item = {'title': title, 'author': author, 'note': note, 'added_at': now()}
    db[shelf].append(item)

def list_(db, shelf):
    for i, b in enumerate(db[shelf], 1):
        a = fby{b[author]} if b.get('author') else ''
        print(f{i}.{b[title]}{a})

def move(db, src, dst, idx):
    idx -= 1
    if idx < 0 or idx >= len(db[src]):
        raise SystemExit('index out of range')
    db[dst].append(db[src].pop(idx))

def parse():
    p = argparse.ArgumentParser(prog='bookbyte')
    sub = p.add_subparsers(dest='cmd', required=True)
    for shelf in ('reading','finished','wishlist'):
        sp = sub.add_parser(f'add-{shelf}')
        sp.add_argument('title')
        sp.add_argument('--author')
        sp.add_argument('--note')
    for shelf in ('reading','finished','wishlist'):
        sub.add_parser(f'ls-{shelf}')
    mv = sub.add_parser('move')
    mv.add_argument('src', choices=['reading','finished','wishlist'])
    mv.add_argument('dst', choices=['reading','finished','wishlist'])
    mv.add_argument('index', type=int)
    return p.parse_args()

def main():
    args = parse()
    db = load()
    if args.cmd.startswith('add-'):
        shelf = args.cmd.split('-',1)[1]
        add(db, shelf, args.title, args.author, getattr(args,'note',None))
        save(db)
    elif args.cmd.startswith('ls-'):
        shelf = args.cmd.split('-',1)[1]
        list_(db, shelf)
    elif args.cmd == 'move':
        move(db, args.src, args.dst, args.index)
        save(db)

if __name__ == '__main__':
    main()
