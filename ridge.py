"""Run python3 ridge.py in a Git checkout, or --profile for the public SVG."""
import datetime as dt
import os
import subprocess, sys, json, urllib.request
from collections import Counter
from pathlib import Path

def counts():
    today = dt.datetime.now(dt.timezone.utc).date()
    first = today - dt.timedelta(days=29)
    if '--profile' in sys.argv:
        dates = []
        for repo in ['AI_Agentic_RAG','code_converter_ollama','OCR_doc_intelligence','code_converter']:
            for page in range(1, 101):
                url = (f'https://api.github.com/repos/Shourya251206/{repo}/commits'
                       f'?author=Shourya251206&since={first}T00:00:00Z&per_page=100&page={page}')
                request = urllib.request.Request(url)
                if os.getenv('GH_TOKEN'):
                    request.add_unredirected_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
                with urllib.request.urlopen(request, timeout=20) as response:
                    items = json.load(response)
                dates.extend(item['commit']['committer']['date'][:10] for item in items)
                if len(items) < 100:
                    break
            else:
                raise RuntimeError('Incomplete history')
    else:
        output = subprocess.check_output(['git','log','--format=%ct'], text=True)
        dates = [str(dt.datetime.fromtimestamp(int(t),dt.timezone.utc).date()) for t in output.split()]
    history = Counter(dates)
    return [history[str(first+dt.timedelta(days=i))] for i in range(30)]

def render(values):
    best = streak = 0
    for n in values:
        streak = streak+1 if n else 0
        best = max(best,streak)
    if '--profile' not in sys.argv:
        print(''.join('·▁▂▃▄▅▆▇█'[min(n,8)] for n in values),
              sum(values),'commits | best streak:',best,'days | 30 days UTC')
        return
    bars = ''
    for i,n in enumerate(values):
        h=4+64*n/max(1,max(values))
        bars+=f'<rect x="{530+18*i}" y="{100-h}" width="12" height="{h}" rx="3" fill="{"#67efd2" if n else "#607ad8"}"/>'
    Path('ridge.svg').write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="136" viewBox="0 0 1100 136">
    <rect width="1100" height="136" rx="16" fill="#10182b"/>
    <text x="32" y="42" fill="#67efd2" font-family="monospace" font-size="17">4 PROJECTS / 30 DAYS UTC</text>
    <text x="32" y="88" fill="#f2f6ff" font-family="sans-serif" font-size="25">{sum(values)} commits · Best streak {best}d</text>{bars}</svg>""")

if __name__ == '__main__':
    render(counts())
