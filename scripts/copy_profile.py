from pathlib import Path
p = Path('assets/124852522.jpeg')
q = Path('assets/profile.png')
if p.exists():
    q.write_bytes(p.read_bytes())
    print('copied')
else:
    print('source not found:', p)
