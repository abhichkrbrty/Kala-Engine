"""Build the repository's passive, hand-laid-out architecture SVGs."""

from __future__ import annotations

import argparse
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def overview(dark: bool) -> str:
    c = ({'bg':'#101827','panel':'#182638','box':'#20364c','text':'#f0f5fb',
          'muted':'#b4c9dd','line':'#82abd0','border':'#456681','accent':'#8bc8f3'} if dark else
         {'bg':'#ffffff','panel':'#f4f8fc','box':'#ffffff','text':'#17324b',
          'muted':'#4d657b','line':'#547fa3','border':'#adc3d7','accent':'#146795'})
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 880" role="img" aria-labelledby="title desc">
<title id="title">KalRu — modular AI orchestration and application runtime</title>
<desc id="desc">A browser connects to a trusted BFF and scoped FastAPI API. Generic adapter/expert/skill execution and Ruru-specific services use reasoning, deterministic package artifacts, persistent context, and an independent inference service. PostgreSQL stores durable state, Redis coordinates work, and Qdrant retrieval is optional.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{c['line']}"/></marker></defs>
<rect width="1200" height="880" rx="16" fill="{c['bg']}"/>
<g font-family="Arial, Helvetica, sans-serif" fill="{c['text']}">''']

    def text(x, y, value, size=17, weight='400', fill=None):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill or c["text"]}">{escape(value)}</text>')

    def box(x, y, w, title, lines, h=104):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{c["box"]}" stroke="{c["border"]}" stroke-width="1.5"/>')
        text(x+18,y+31,title,20,'600')
        for n,line in enumerate(lines):text(x+18,y+58+n*24,line,17,fill=c['muted'])

    def arrow(points, dashed=False):
        dash=' stroke-dasharray="5 5"' if dashed else ''
        svg.append(f'<path d="{points}" fill="none" stroke="{c["line"]}" stroke-width="1.8" marker-end="url(#arrow)"{dash}/>')

    text(32,43,'KALRU',28,'700',c['accent'])
    text(172,43,'Modular AI orchestration & application runtime',25,'600')
    text(32,75,'Verified component boundaries · private implementation, public engineering showcase',17,fill=c['muted'])
    text(32,119,'APPLICATION & TRUST BOUNDARY',14,'700',c['accent'])
    box(32,137,306,'Product application',['React · Next.js · TypeScript','Same-origin product requests'])
    box(392,137,352,'Trusted BFF',['Auth.js session and access policy','Server-signed principal assertion'])
    box(798,137,370,'API / authentication',['FastAPI validation and scoped access','No client-selected backend identity'])
    arrow('M 338 189 H 386')
    arrow('M 744 189 H 792')

    svg.append(f'<rect x="32" y="288" width="1136" height="319" rx="12" fill="{c["panel"]}" stroke="{c["border"]}"/>')
    text(52,318,'KALRU APPLICATION RUNTIME',14,'700',c['accent'])
    box(52,340,454,'Generic orchestration',['Product adapters → experts → atomic skills','Ordered workflows and side-effect traces'])
    box(640,340,508,'Ruru product services',['Profile readiness · canonical conversations','Idempotency · message lifecycle · context'])
    arrow('M 980 241 V 264 H 280 V 334')
    arrow('M 980 264 H 894 V 334')

    box(52,480,310,'Reasoning / context',['Bounded request preparation','Scoped retrieval channels'])
    box(442,480,310,'Deterministic package',['Validated source artifacts','Reproducible lineage'])
    box(832,480,316,'Inference boundary',['Model / provider policy','Capacity and health controls'])
    arrow('M 280 444 V 474')
    arrow('M 820 444 V 459 H 597 V 474')
    arrow('M 1000 444 V 474')
    arrow('M 362 532 H 400 V 591 H 800 V 532 H 826')
    arrow('M 752 532 H 826')

    text(32,662,'CONTEXT',14,'700',c['accent'])
    text(432,662,'PERSISTENCE',14,'700',c['accent'])
    text(832,662,'MODEL SERVING',14,'700',c['accent'])
    box(32,686,340,'Memory / knowledge / learning',['Bounded context and provenance','Optional Qdrant retrieval index'],112)
    box(432,686,340,'PostgreSQL + Redis',['Durable product / request state','Rate limits and coordination'],112)
    box(832,686,336,'Independent GPU service',['Authenticated HTTP → vLLM','Pinned model revision and cache'],112)
    arrow('M 206 584 V 680')
    arrow('M 1148 392 H 1182 V 633 H 602 V 680')
    arrow('M 990 584 V 680')
    text(32,842,'Package calls and HTTP serving are separate integration mechanisms. Hosting / qualification status is documented.',16,fill=c['muted'])
    svg.append('</g></svg>\n')
    return '\n'.join(svg)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for theme in ['light','dark']:
        path = ROOT / f'assets/architecture/system-{theme}.svg'
        expected = overview(theme == 'dark')
        if args.check:
            if path.read_text() != expected:
                raise SystemExit(f'Outdated overview: {path.relative_to(ROOT)}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected)
    print('PASS: overview SVGs match layout source' if args.check else 'Built light and dark overview SVGs')
