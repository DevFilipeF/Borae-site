from pathlib import Path

patterns = ['../avisos/avisos.html', '/Borae-site-SiteBorae/app/avisos/avisos.html']
paths = [
    Path('app/organograma/organograma.html'),
    Path('app/eventos/eventos.html'),
]
for path in paths:
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines()
    filtered = [line for line in lines if not any(p in line for p in patterns)]
    path.write_text('\n'.join(filtered) + ('\n' if text.endswith('\n') else ''), encoding='utf-8')
    print(f'Updated {path}: removed {len(lines) - len(filtered)} lines')
