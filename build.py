from pathlib import Path
from html import escape as e
import json, math

chapters = [
("Git과 GitHub Desktop","로컬에서 수정한 파일을 커밋하고 원격 저장소의 기록과 대조합니다."),
("R 문법과 RStudio","CSV를 읽고 조건에 맞는 시료를 골라 집단별 평균을 구합니다."),
("분포와 통계 검정","자료의 중심과 산포를 설명하고 연구 설계에 맞는 검정을 선택합니다."),
("p값과 다중검정","Bonferroni와 BH 보정의 목적을 구분하고 사후검정 결과를 읽습니다."),
("검정력과 Olink 연구 설계","효과 크기와 변동성을 바꿔 필요한 시료 수를 계산합니다."),
("결측값과 대치법","측정값이 빠진 이유를 추론하고 대치 전후의 결론을 비교합니다."),
("차등 발현 분석과 집단 비교","비교 방향을 정하고 변화량과 보정 p값을 함께 해석합니다."),
("강도와 카운트의 통계 모형","limma와 edgeR이 서로 다른 측정값의 변동을 다루는 방식을 배웁니다."),
("GO와 유전자 집합 분석","DAVID와 Enrichr의 목록 분석을 순위 기반 GSEA와 비교합니다."),
("단백질 상호작용 네트워크","연결의 근거를 살피고 직접 결합과 기능적 연관을 구별합니다."),
("데이터를 설명하는 그래프","같은 표를 막대, 점, 산점도, 열지도로 그려 질문에 맞는 그림을 고릅니다.")]
groups={1:'도구 익히기',3:'통계와 연구 설계',6:'단백질 데이터 분석',9:'기능 해석과 시각화'}
def page(title,body,deck=False,nested=False):
    path='../' if deck or nested else ''
    return f'''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} · BMRI</title><link rel="stylesheet" href="{path}style.css"><body class="{'deck' if deck else 'home'}">{body}</body></html>'''
def read(p):
    return json.loads(p.read_text())
def link(url,name):
    return f'<a href="{e(url)}">{e(name)}</a>'
readme='''# BMRI 강의 노트 · 단백질체 생물정보학 입문

코딩과 통계를 처음 배우는 연구자를 위한 11개 챕터의 1차 초안입니다. 단백질 신호가 두 집단에서 달라 보일 때 그 차이를 어떻게 측정하고 설명할지 배웁니다.

## 수강 방법

저장소 전체를 내려받아 [강의 홈](index.html)을 브라우저에서 엽니다. GitHub 파일 화면에서는 HTML 소스가 보입니다. 방향키로 이동하고 Home과 End로 첫 장과 끝 장을 엽니다. 마지막 슬라이드에서 실습 파일과 참고 자료를 찾을 수 있습니다. 1장과 2장의 화면은 오프라인에서도 열립니다. 설치 파일 다운로드와 외부 문서 열람에는 인터넷이 필요합니다.

R과 RStudio를 설치하고 해당 장의 폴더를 작업 폴더로 선택합니다. 예제 숫자는 학습용이며 서로 다른 장의 자료를 임의로 합치지 않습니다. 실제 연구에서는 측정 플랫폼과 연구 설계에 맞는 가정을 다시 확인합니다.

## 강의 구성

'''
dots=''
for i in range(46):
    for j in range(15):
        z=math.sin(i*.22+j*.19)
        dots+=f'<circle cx="{9*i}" cy="{82+31*z+(j-7)*(5+2*math.cos(i*.26)):.1f}" r="{1.1+1.7*(1+z)/2:.1f}" fill="{"#ffad70" if j in [5,6] else "#70dcc8"}"/>'
home=f'''<header><b>BMRI　/　LECTURE NOTES</b><span>2026　 ·　 VOL. 01</span></header><div class="hero"><div><small>PROTEOMICS　 /　 01 — 11</small><h1>단백질체<br>생물정보학 입문</h1><p>처음 쓰는 R부터 단백질 네트워크 해석까지</p><a href="01/index.html">첫 강의 시작하기　→</a></div><svg aria-hidden="true" viewBox="-5 -5 420 175">{dots}</svg></div>'''
for i,(title,goal) in enumerate(chapters,1):
    n=f'{i:02}'
    folder=Path(n)
    slides=read(folder/'content.json')
    refs=read(folder/'refs.json') if (folder/'refs.json').exists() else {}
    if i == 2:
        script = ['# 02 폴더에서 실행합니다. results/means.csv는 다시 실행하면 갱신됩니다.']
        for j, item in enumerate(slides, 1):
            if item.get('code'):
                script.extend(['', f"# {j:02} · {item['title']}", item['code']])
        (folder/'lesson.R').write_text('\n'.join(script)+'\n')
    if i in (1, 2):
        steps = []
        for j, item in enumerate(slides, 1):
            details = ''.join('<li>'+e(t)+'</li>' for t in item['points'])
            steps.append(f'<h2><a href="index.html#{j}">{j}. {e(item["title"])}</a></h2><p>{e(item["body"])}</p><ol>{details}</ol>')
            steps.extend(link(u,k) for k,u in item.get('links',{}).items())
            if item.get('code'):
                steps.append('<pre>'+e(item['code'])+'</pre>')
            steps.append('<p>'+e(item['note'])+'</p>')
            if item.get('image'):
                steps.append(f'<img loading="lazy" src="{e(item["image"])}" alt="{e(item["alt"])}">')
        (folder/'practice.html').write_text(page(title, '<div class="guide"><h1>'+title+' 실습 노트</h1><a href="index.html">슬라이드 열기</a> · <a href="credits.html">화면 출처</a>'+''.join(steps)+'</div>', nested=True))
    files=sorted(p.name for p in folder.iterdir() if p.suffix.lower() in ('.r','.csv','.tsv','.txt'))
    if i in groups:
        home+=f'<h2>{groups[i]}</h2>'
        readme+=f'### {groups[i]}\n\n'
    home+=f'<a class="row" href="{n}/index.html"><b>{n}</b><strong>{title}</strong><span>{goal}</span><em>{len(slides)+1}장　↗</em></a>'
    readme+=f'#### [{n}. {title}]({n}/index.html)\n\n{goal}\n\n'
    if i in (1, 2):
        readme+=f'[화면과 함께 읽는 실습 노트]({n}/practice.html) · [캡처 출처]({n}/credits.html)\n\n'
    for s in slides:
        readme+=f"- **{s['title']}**　{s['body']}\n"
    readme+='\n'+ ' · '.join(f'[{p}]({n}/{p})' for p in files)+'\n\n'
    resources=[link(p,p) for p in files]+[link(url,name) for name,url in refs.items()]
    resources.append(link(f'../{i+1:02}/index.html','다음 강의 → '+chapters[i][0]) if i<11 else link('../index.html','전체 강의로 돌아가기'))
    slides.append(dict(title='복습과 실습 자료',body=goal,points=[],note='앞의 실습을 다시 실행하고, 결과를 처음 보는 동료에게 자신의 말로 설명해 보세요.'))
    html=''
    for j,s in enumerate(slides,1):
        media=''
        if s.get('image'):
            src=e(s['image'])
            alt=e(s.get('alt',s['title']))
            media=f'<figure><a href="{src}" target="_blank" rel="noreferrer"><img src="{src}" alt="{alt}">{alt} ↗</a></figure>'
        elif s.get('code'):
            media='<pre>'+e(s['code'])+'</pre>'
        li=''.join('<li>'+e(t)+'</li>' for t in s['points'])
        links = resources if j == len(slides) else [link(u,k) for k,u in s.get('links',{}).items()]
        extra = ''.join('<li>'+t+'</li>' for t in links)
        html+=f'''<section hidden><header><a href="../index.html">BMRI　/　전체 강의</a><span>{n}　 {title}</span></header>
        <article><small>CHAPTER {n}　 /　 {j:02}</small><h1>{e(s['title'])}</h1>
        <div class="split"><div><p>{e(s['body'])}</p><ul>{li}{extra}</ul></div>{media}</div></article>
        <aside>{e(s['note'])}</aside></section>'''
    html+='<nav><button id="prev" aria-label="이전 슬라이드">←</button><output></output><button id="next" aria-label="다음 슬라이드">→</button></nav><script src="../deck.js"></script>'
    (folder/'index.html').write_text(page(title,'<main>'+html+'</main>',True))
Path('index.html').write_text(page('강의 홈',home))
Path('README.md').write_text('\n'.join(l.rstrip() for l in readme.splitlines())+'''
## 다음 논의 사항

장별 강의 시간, 실습 환경과 버전, Olink 플랫폼과 예제 자료, 추가 화면 캡처 범위는 사용자와 조율할 예정입니다. 현재 로컬 강의 홈을 제공하며 공개 배포는 별도입니다.

## 편집

[작업 지침](Agent.md)을 따릅니다. 각 폴더의 content.json과 refs.json, 공통 구성은 build.py에서 수정한 뒤 저장소 루트에서 `python3 build.py`를 실행합니다. README와 HTML은 자동 생성됩니다.
''')
