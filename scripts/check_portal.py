from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
ROOT=Path(__file__).resolve().parents[1]
PORTAL=ROOT/'portal'
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]; self.noindex=False; self.canonical=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content',''): self.noindex=True
        if tag=='link' and a.get('rel')=='canonical': self.canonical=a.get('href')
        for key in ('href','src'):
            if key in a: self.links.append(a[key])
def check():
    reg=json.loads((ROOT/'registry/services.json').read_text(encoding='utf-8-sig'))
    assert reg['portal_status']=='public_navigation'
    assert reg['canonical_host']=='agentready.world2.co'
    assert len({s['id'] for s in reg['systems']})==4
    assert {s['id'] for s in reg['systems']}=={'research','engineering','technology','applications'}
    assert {s['id']:s['mcp'] for s in reg['services']}=={'engineering':'https://are.world2.co/mcp','enterprise':'https://aent.world2.co/mcp'}
    assert all(s['auth_boundary']=='independent' for s in reg['services'])
    assert all('service' not in d for d in reg['domains'] if d['status']=='research_pilot')
    for r in reg['systems']+reg['domains']:
        assert (PORTAL/r['path'].strip('/')/'index.html').is_file(), r
    files=list(PORTAL.rglob('*.html'))
    assert len(files)==10, len(files)
    for p in files:
        raw=p.read_text(encoding='utf-8')
        parser=Page(); parser.feed(raw)
        assert not parser.noindex,p
        route=p.parent.relative_to(PORTAL).as_posix()
        assert parser.canonical=='https://agentready.world2.co/'+('' if route=='.' else route+'/'),p
        assert 'vercel.app' not in raw and 'enterprise/mcp' not in raw,p
        assert '/ecosystem/' in parser.links,p
        assert '/methodology/' in parser.links,p
        for target in parser.links:
            u=urlsplit(target)
            if u.scheme:
                assert (u.scheme=='https' and u.hostname in {'github.com','are.world2.co','aent.world2.co','agentready.world2.co'}) or (u.scheme=='mailto' and u.path=='liang.rao@world2.co'), target
            elif u.path:
                assert u.path.startswith('/'), target
                q=PORTAL/u.path.lstrip('/')
                assert (q/'index.html' if u.path.endswith('/') else q).is_file(), (p,target)
    assert (PORTAL/'methodology/index.html').is_file()
    for path in ('MISSION.md','RESEARCH_SCOPE.md','IMPLEMENTATION_METHOD.md','DOMAIN_BUILD_STANDARD.md','BUILDER_TOOLKIT.md','templates/asset-capability-card.md','templates/task-evidence-acceptance.md','templates/domain-profile.md'):
        assert (ROOT/'methodology'/path).is_file(), path
    assert 'https://agentready.world2.co/methodology/' in (PORTAL/'sitemap.xml').read_text()
    assert 'noindex' not in (ROOT/'vercel.json').read_text()
    assert (PORTAL/'robots.txt').is_file() and (PORTAL/'sitemap.xml').is_file()
    print(f'PASS: {len(files)} pages, 4 systems, 3 domains, 2 independent services')
if __name__=='__main__': check()