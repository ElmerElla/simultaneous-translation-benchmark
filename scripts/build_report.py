"""Build the offline HTML report from the final Markdown, using the standard library."""
import html
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPO='https://github.com/ElmerElla/simultaneous-translation-benchmark'


def inline(text):
    text=html.escape(text)
    text=re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
    text=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)
    def link(m):
        label,url=m.groups();url=url.replace('../evidence/','evidence/').replace('../media/','media/').replace('../data/','data/')
        if url.startswith(REPO+'/releases/download/'):
            url='media/'+url.rsplit('/',1)[-1]
        if url.startswith('media/') and '.mp4' in url:
            filename=url[len('media/'):];bare=filename.split('#')[0];point=filename.split('#t=')[-1] if '#t=' in filename else '0'
            return f'<a class="seek" href="media/{filename}" data-video="{bare[:-4]}" data-time="{point}">{label}</a>'
        if '/' not in url and url.endswith('.md'):url='docs/'+url
        if url=='../benchmark-results.xlsx':url='benchmark-results.xlsx'
        return f'<a href="{url}">{label}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,text)


def render(markdown,products,media,gemini_recordings=()):
    lines=markdown.splitlines();parts=[];nav=[];i=0
    products = [{**p, 'cases': [c for c in p['cases'] if c.get('adopted') is not False]} for p in products]
    used_media = {c['video_id'] for p in products for c in p['cases']}
    media = [m for m in media if m['id'] in used_media]
    case_count = sum(len(p['cases']) for p in products)
    by_name={p['name']:p for p in products}
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'));text=line[level:].strip()
            ident=by_name[text]['slug'] if text in by_name else 'section-'+str(len(nav))+'-'+str(i)
            parts.append(f'<h{level} id="{ident}">{inline(text)}</h{level}>')
            if level==2:nav.append((ident,text))
            if text in by_name:
                p=by_name[text]
                parts.append('<div class="video-list">')
                product_media = [m for m in media if m['product']==p['slug']]
                product_media.sort(key=lambda m: next(i for i,c in enumerate(p['cases']) if c['video_id']==m['id']))
                for m in product_media:
                    case=next(c for c in p['cases'] if c['video_id']==m['id'])
                    parts.append(f'<figure class="video-card"><figcaption><strong>{m["id"]}</strong> <span>{m["public_duration_s"]:.1f} s · redacted viewing copy</span></figcaption><video id="video-{m["id"]}" controls playsinline preload="none" poster="{case["evidence_image"]}" src="media/{m["file"]}"></video><a href="media/{m["file"]}">Download video</a></figure>')
                parts.append('</div>')
            if text == 'Gemini 4 supplementary retest':
                parts.append('<div class="video-list">')
                for recording in gemini_recordings:
                    label = html.escape(recording['label'])
                    filename = html.escape(recording['file'])
                    poster = html.escape(recording['poster'])
                    parts.append(
                        f'<figure class="video-card"><figcaption><strong>{label}</strong></figcaption>'
                        f'<video id="video-{filename[:-4]}" controls playsinline preload="none" '
                        f'poster="{poster}" src="media/{filename}"></video>'
                        f'<a href="media/{filename}">Download video</a></figure>'
                    )
                parts.append('</div>')
            if text.startswith('Doubao Mac short-utterance and pause examples'):
                for normal in by_name['Parley Voice'].get('normal_translation', {}).get('recordings', []):
                    url='media/'+normal['file']
                    parts.append(f'<figure class="video-card"><figcaption><strong>Doubao Mac supplementary example {normal["id"]}</strong></figcaption><video id="video-{normal["file"][:-4]}" controls playsinline preload="none" src="{url}"></video><a href="{url}">Play or download example {normal["id"]}</a></figure>')
            i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',c) for c in cells):rows.append(cells)
                i+=1
            parts.append('<div class="table-scroll"><table>')
            for j,row in enumerate(rows):
                tag='th' if j==0 else 'td'
                parts.append('<tr>'+''.join(f'<{tag}>{inline(c)}</{tag}>' for c in row)+'</tr>')
            parts.append('</table></div>');continue
        if line.startswith('- '):
            items=[]
            while i<len(lines) and lines[i].startswith('- '):items.append('<li>'+inline(lines[i][2:])+'</li>');i+=1
            parts.append('<ul>'+''.join(items)+'</ul>');continue
        im=re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)',line)
        if im:
            label,url=im.groups();url=url.replace('../evidence/','evidence/')
            parts.append(f'<figure class="evidence"><a href="{html.escape(url)}"><img loading="lazy" alt="{html.escape(label)}" src="{html.escape(url)}"></a><figcaption>{html.escape(label)} · Click for full size</figcaption></figure>');i+=1;continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','- ','![')):
            paragraph.append(lines[i]);i+=1
        parts.append('<p>'+inline('\n'.join(paragraph)).replace('\n','<br>')+'</p>')
    toc=''.join(f'<a href="#{ident}">{html.escape(text)}</a>' for ident,text in nav)
    css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;color:#243447;background:#f4f6f8;font:16px/1.85 "Segoe UI","Microsoft YaHei",sans-serif}a{color:#176e97;text-decoration:none}a:hover{text-decoration:underline}aside{position:fixed;inset:0 auto 0 0;width:245px;padding:38px 24px;background:#172e42;color:#dce7ef;overflow-y:auto}aside b{display:block;font-size:22px;color:white;line-height:1.6;margin-bottom:8px}aside small{color:#a8becd}nav{margin-top:30px}nav a{display:block;color:#dce7ef;padding:7px 0;font-size:14px}main{max-width:1310px;margin-left:245px;padding:48px 54px 100px}article{background:white;border:1px solid #e0e7ed;border-radius:14px;padding:38px 46px;box-shadow:0 6px 24px #172e4206}h1{font-size:36px;line-height:1.45;margin:0 0 20px;color:#15364c}h2{scroll-margin-top:24px;border-top:1px solid #e0e7ed;padding-top:38px;margin-top:46px;font-size:26px;color:#183e55}h3{font-size:19px;margin:28px 0 10px;color:#245d78}p{margin:12px 0 20px}li{margin:10px 0}.table-scroll{overflow-x:auto;margin:24px 0 30px}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.7}th{background:#e9f0f4;color:#234b63;text-align:left;white-space:nowrap}td,th{padding:12px 14px;border:1px solid #dbe4eb;vertical-align:top}tbody tr:nth-child(even),tr:nth-child(even){background:#f8fafb}code{font-size:.9em;border-radius:4px;background:#edf2f5;padding:2px 5px;overflow-wrap:anywhere}.video-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin:26px 0}.video-card{border:1px solid #dce5eb;background:#f7fafc;border-radius:8px;margin:0;padding:14px}.video-card figcaption{font-size:13px;margin-bottom:10px;display:flex;flex-wrap:wrap;gap:6px}.video-card span{color:#69808e}video{width:100%;aspect-ratio:16/9;background:#000;border-radius:4px}.video-card>a{font-size:13px}.evidence{margin:20px 0 38px;border:1px solid #dfe6ec;background:#f8fafb;border-radius:8px;padding:16px}.evidence img{display:block;max-width:100%;max-height:650px;width:auto;margin:auto}.evidence figcaption{font-size:12px;color:#6f8290;margin-top:10px;text-align:center}.notice{border-left:3px solid #2194ae;background:#edf7fa;padding:12px 18px;margin:0 0 30px;font-size:14px}.top{font-size:12px;letter-spacing:2px;color:#7b91a0;margin-bottom:12px}.summary{display:flex;gap:12px;margin:22px 0}.summary span{padding:9px 15px;background:#f0f6f8;border:1px solid #d7e5eb;border-radius:7px;font-size:14px}@media(max-width:1000px){aside{display:none}main{margin-left:0;padding:24px 16px}article{padding:24px}.video-list{grid-template-columns:1fr}h1{font-size:28px}}@media print{aside,.video-list{display:none}main{margin:0;padding:0}article{border:0;box-shadow:none;padding:10px}a{color:inherit}.evidence{break-inside:avoid}h2{break-before:page}}'''
    js='''document.querySelectorAll('a.seek').forEach(a=>a.addEventListener('click',e=>{const v=document.getElementById('video-'+a.dataset.video);if(!v)return;e.preventDefault();v.scrollIntoView({behavior:'smooth',block:'center'});const seek=()=>{v.currentTime=Number(a.dataset.time);v.pause();};if(v.readyState>=1)seek();else{v.addEventListener('loadedmetadata',seek,{once:true});v.load();}}));'''
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Seven Simultaneous Interpretation Applications: Test Report</title><style>'+css+'</style></head><body><aside><b>Simultaneous Interpretation<br>Test Report</b><small>Windows · Chinese to English<br>November 2026</small><nav>'+toc+'</nav></aside><main><div class="top">SIMULTANEOUS TRANSLATION · EVIDENCE REVIEW</div><article><div class="notice">Offline report. Test speech and cloned voice are retained with permission. Personal interface areas are redacted. Videos are bundled in media/. Quantitative findings come from the local originals.</div><div class="summary"><span>'+str(len(products))+' applications</span><span>'+str(case_count)+' adopted scenarios</span><span>'+str(len(media))+' adopted videos</span></div>'+''.join(parts)+'<h2>Test input audio</h2><p>S01 standard test script (spoken in Chinese):</p><audio controls preload="none" src="media/s01-input.wav"></audio><p>Transync voice-cloning reference:</p><audio controls preload="none" src="media/clone-reference.wav"></audio></article></main><script>'+js+'</script></body></html>'


def main():
    markdown=(ROOT/'docs/report.md').read_text(encoding='utf-8')
    products=json.loads((ROOT/'data/results.json').read_text(encoding='utf-8'))
    media=json.loads((ROOT/'data/media-manifest.json').read_text(encoding='utf-8'))
    gemini = json.loads((ROOT/'data/parley-gemini-20261207.json').read_text(encoding='utf-8'))
    (ROOT/'report.html').write_text(render(markdown,products,media,gemini['recordings']),encoding='utf-8')
    print('Built report.html from final Markdown')


if __name__=='__main__':main()
