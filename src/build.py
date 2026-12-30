"""Shane's own site (original/) plus the refresh. Writes ../site (the files to host) and ../preview (every page in one, not committed). Run: python3 src/build.py"""
import pathlib,re,shutil,random
from PIL import Image
S=pathlib.Path(__file__).parent;R=S.parent;O=S/'original'
LI='https://www.linkedin.com/in/shane-knisley-a215b037/'
def icon(d): return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I=dict(cloud=icon('<path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.1 9.6 4.3 4.3 0 0 0 7 18z"/>'),
shield=icon('<path d="M12 3l7.5 2.8v5.4c0 4.6-3.1 8-7.5 9.8-4.4-1.8-7.5-5.2-7.5-9.8V5.8z"/><path d="M8.8 12l2.3 2.3 4.2-4.5"/>'),
spark=icon('<path d="M11 4l1.7 4.8L17.5 10.500l-4.800 1.700L11 17l-1.700-4.800L4.500 10.500l4.800-1.700z"/><path d="M18.500 15v5M16 17.500h5"/>'),
person=icon('<circle cx="12" cy="8" r="4"/><path d="M4.500 20.500c.6-4 3.700-6 7.500-6s6.900 2 7.500 6"/>'),
net=icon('<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>'),
key=icon('<circle cx="8" cy="12" r="4.500"/><path d="M12.500 12H21M18 12v4"/>'),
eye=icon('<path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="3"/>'))
LISVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm2 7v8h2.600v-8zm1.300-4.100a1.500 1.500 0 1 0 0 3 1.500 1.500 0 0 0 0-3zM10.500 10v8h2.600v-4.300c0-1.200.6-1.800 1.500-1.800s1.400.6 1.400 1.800V18h2.600v-4.900c0-2.200-1.200-3.300-2.900-3.300-1.200 0-2.100.5-2.600 1.300V10z"/></svg>'
def linkedin(cls,text): return f'<a class="{cls} linkedin" href="{LI}" target="_blank" rel="me noopener">{LISVG}{text}</a>'
GHSVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'
def github(cls,text): return f'<a class="{cls} linkedin" href="https://github.com/shaneknisley" target="_blank" rel="me noopener">{GHSVG}{text}</a>'
LOGO='<img class="logo" src="assets/logo.svg" alt="" width="56" height="56">'

def pines(seed,n,y,h0,h1,fill):
    r=random.Random(seed);d=''
    for i in range(n):
        x=1440*i/n+r.uniform(-9,9);h=r.uniform(h0,h1);w=h*.2
        d+=f'M{x:.0f} {y-h:.0f}l{w*.55:.0f} {h*.38:.0f}h{-w*.25:.0f}l{w*.5:.0f} {h*.3:.0f}h{-w*.3:.0f}l{w*.5:.0f} {h*.32:.0f}v40h{-2*w:.0f}v-40l{w*.5:.0f} {-h*.32:.0f}h{-w*.3:.0f}l{w*.5:.0f} {-h*.3:.0f}h{-w*.25:.0f}z'
    return f'<path d="{d}" fill="{fill}"/>'
SCENE=f'''<svg class="scene" viewBox="0 0 1440 330" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 210C120 180 210 190 320 170C500 140 700 190 900 150C1100 120 1280 170 1440 130V330H0Z" fill="#23495b"/>
<path d="M150 300C250 250 330 215 400 170C450 135 490 95 545 78C575 68 600 74 628 86C660 100 690 96 722 116C770 146 800 180 860 204C940 236 1030 250 1110 290V330H150Z" fill="#3a7280"/>
<path d="M566 74C590 68 606 76 628 86C660 100 690 96 722 116C770 146 800 180 860 204C940 236 1030 250 1110 290V330H640C600 270 610 230 588 190C570 150 590 110 566 74Z" fill="#2a566a"/>
<path d="M440 142C480 105 510 88 545 78C556 74 562 73 567 76C578 100 580 120 576 146C562 132 556 160 544 172C536 154 522 150 512 172C502 152 488 152 474 170C468 150 452 152 440 142Z" fill="#e3f4f1"/>
<path d="M567 76C592 68 606 76 628 86C660 100 690 96 722 116C738 126 752 138 766 150C746 148 732 142 720 160C708 140 694 136 682 156C668 134 652 130 640 150C626 130 606 126 592 146C580 126 584 104 567 76Z" fill="#a9ccd0"/>
<path d="M0 258C140 224 260 250 400 232C560 212 680 254 840 238C1040 220 1240 252 1440 218V330H0Z" fill="#1a3a4d"/>{pines(5,70,312,34,66,'#122c3d')}{pines(9,46,334,50,92,'#0d2030')}</svg>'''
RIDGE=f'<svg class="scene" viewBox="0 0 1440 92" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 60C160 30 300 50 440 34C560 20 640 0 720 8C830 20 900 50 1040 44C1200 36 1320 56 1440 40V92H0Z" fill="#1c4052"/>{pines(4,80,88,18,38,"#0c1e2d")}</svg>'

def art(b): return f'<svg class="art" viewBox="36 38 228 130" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="3">{b}</g></svg>'
A,G,L,D='#77d8c9','#e2b56b','#6f94aa','#1d3b50'
dots=''.join(f'<circle cx="{x}" cy="120" r="6" fill="{D}" stroke="{L}"/><path d="M{x} 108V{y}" stroke="{L}"/>' for x,y in((70,86),(105,96),(196,92),(231,82)))
grid=''.join(f'<rect x="{168+c*24}" y="{64+r*26}" width="17" height="19" rx="3" fill="{G if (r,c)==(1,1) else A if (r+c)%3!=2 else D}" stroke="none"/>' for r in range(3) for c in range(3))
ART=dict(
investigation=art(f'<path d="M50 120H250" stroke="{L}"/>{dots}<circle cx="150" cy="120" r="8" fill="{G}" stroke="none"/><circle cx="150" cy="112" r="32" stroke="{A}" stroke-width="5" fill="#77d8c91c"/><path d="M173 136l22 22" stroke="{A}" stroke-width="8"/>'),
compliance=art(f'<rect x="56" y="54" width="56" height="70" rx="6" fill="{D}" stroke="{L}"/><rect x="66" y="66" width="56" height="70" rx="6" fill="{D}" stroke="{L}"/><path d="M78 84h32M78 98h32M78 112h20" stroke="{A}"/><path d="M130 101h24M147 93l8 8-8 8" stroke="{G}"/>{grid}'),
patterns=art(f'<rect x="54" y="48" width="192" height="106" rx="10" stroke="{A}" stroke-dasharray="8 7"/><rect x="70" y="66" width="70" height="70" rx="8" fill="{D}" stroke="{L}"/><rect x="160" y="66" width="70" height="70" rx="8" fill="{D}" stroke="{L}"/><path d="M118 101h64" stroke="{G}"/><rect x="92" y="88" width="26" height="26" rx="5" fill="{A}" stroke="none"/><rect x="182" y="88" width="26" height="26" rx="5" fill="{A}" stroke="none"/>'),
ops=art(f'<path d="M60 58h104a10 10 0 0 1 10 10v44a10 10 0 0 1-10 10H92l-20 18v-18H60a10 10 0 0 1-10-10V68a10 10 0 0 1 10-10z" fill="{D}" stroke="{A}"/><path d="M68 80h84M68 98h50" stroke="{L}"/><circle cx="136" cy="98" r="7" fill="{G}" stroke="none"/><path d="M143 99C166 102 176 112 192 116" stroke="{G}" stroke-dasharray="2 7"/><path d="M196 74h34l18 18v58h-52z" fill="{D}" stroke="{L}"/><path d="M208 108h28M208 134h28" stroke="{L}"/><path d="M208 121h28" stroke="{G}" stroke-width="5"/>'),
consulting=art(''.join(f'<path d="M150 100L{x} {y}" stroke="{L}"/><circle cx="{x}" cy="{y}" r="13" fill="{D}" stroke="{c}"/>' for x,y,c in((72,64,A),(72,138,L),(228,64,L),(228,138,G)))+f'<circle cx="150" cy="100" r="40" fill="{D}" stroke="{A}"/><path d="M138 112h24a10 10 0 0 0 1-20 15 15 0 0 0-28 1 10 10 0 0 0 3 19z" stroke="{A}" fill="#77d8c930"/>'),
atlas=art(f'<path d="M40 60q10-7 20 0t20 0M214 156q10-7 20 0t20 0M44 150q10-7 20 0t20 0" stroke="{L}"/><path d="M94 122C84 96 108 62 146 56C186 50 222 74 218 106C214 138 176 148 146 146C120 144 102 142 94 122Z" fill="#1f5a58" stroke="{A}"/><path d="M116 116C112 96 130 78 152 76C178 74 196 88 192 106C188 124 166 128 148 126C132 124 120 126 116 116Z" stroke="{A}" opacity=".6"/><path d="M106 128C128 112 140 124 158 108S178 92 184 84" stroke="{G}" stroke-dasharray="3 8"/><path d="M184 86c-9-12-13-18-13-25a13 13 0 0 1 26 0c0 7-4 13-13 25z" fill="{G}" stroke="none"/><circle cx="184" cy="61" r="5" fill="#0f2234" stroke="none"/>'))

LAYERS=[('Edge','shield','Filter traffic before it reaches anything','The front door should be the only door. Requests are inspected and encrypted before they get near a server.',['AWS WAF','Network Firewall','Load balancers','TLS'],'What can reach this system from the internet?'),
('Identity','person','Give each person and service only what it needs','Access is granted for a job, not for convenience, and passwords and keys live in one managed place.',['IAM','Active Directory','Secrets Manager'],'Who can change this, and how do you know?'),
('Network','net','Keep public and private apart','Segments and private endpoints limit how far a problem can spread if one part fails.',['VPC','Private subnets','Security groups','Private endpoints'],'If one server is compromised, what else can it reach?'),
('Data','key','Encrypt it wherever it lives and moves','Storage, databases, backups and connections are all covered, with clear ownership of the keys.',['AWS KMS','PKI','Encrypted RDS and S3'],'Who controls the keys?'),
('Watch','eye','Record what happens and act on it','Logs, configuration checks and threat detection give operators and assessors the same evidence.',['CloudTrail','GuardDuty','AWS Config','Security Hub'],'Would you notice if it happened tonight?')]
stops=''.join(f'<button class="stop" type="button" role="tab" id="stop-{n.lower()}" aria-controls="layer-{n.lower()}"><i>{I[i]}</i>{n}</button>' for n,i,*_ in LAYERS)
panels=''.join(f'<div class="layer" role="tabpanel" id="layer-{n.lower()}" aria-labelledby="stop-{n.lower()}"><div><h3>{t}</h3><p>{d}</p><div class="chips">'+''.join(f'<span class="chip">{c}</span>' for c in cs)+f'</div></div><div class="asks"><strong>What an assessor will ask</strong><p>{q}</p></div></div>' for n,_,t,d,cs,q in LAYERS)
SECTION=f'<section class="section light" style="padding-top:0"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">How I think</p><h2>Security, one layer at a time.</h2></div><p>Follow a request through a secure workload. Pick a layer to see what I’d put there and the question it has to answer.</p></div><div class="layers"><div class="stops" role="tablist" aria-label="Layers of a secure workload">{stops}</div>{panels}</div></div></section>'

BADGES=[('aws-architect-professional','AWS Certified Solutions Architect – Professional'),('aws-security-specialty','AWS Certified Security – Specialty'),('aws-architect-associate','AWS Certified Solutions Architect – Associate'),('aws-cloudops-associate','AWS Certified CloudOps Engineer – Associate'),('cissp','Certified Information Systems Security Professional (CISSP)')]
def badge(k,alt):
    w,h=Image.open(S/'badges'/f'{k}.webp').size
    return f'<img src="assets/badges/{k}.webp" alt="{alt}" width="{w}" height="{h}" decoding="async">'
C='https://aws.amazon.com/certification/certified-'
CERTS={'aws-architect-professional':('Designing solutions to complex problems on AWS while improving security, cost and performance.',C+'solutions-architect-professional/'),
'aws-security-specialty':('Creating and implementing security solutions in the AWS Cloud, including data protection and encryption.',C+'security-specialty/'),
'aws-architect-associate':('Knowledge across the breadth of AWS services, with a focus on designs that balance cost and performance.',C+'solutions-architect-associate/'),
'aws-cloudops-associate':('Monitoring and maintaining AWS workloads, including security controls, networking and business continuity.',C+'cloudops-engineer-associate/'),
'cissp':('Designing, implementing and managing a cybersecurity program. Requires five years of work experience.','https://www.isc2.org/certifications/cissp')}
def cert(k,t):
    d,u=CERTS[k];aws=k!='cissp'
    return f'<article class="card degree cert">{badge(k,"")}<div><h3>{t}</h3><p class="honors">{"Amazon Web Services" if aws else "ISC2"}</p><p>{d}</p><a class="text-link" href="{u}" target="_blank" rel="noopener" aria-label="{t}: read about it at {"AWS" if aws else "ISC2"}">Read about it at {"AWS" if aws else "ISC2"}<span aria-hidden="true">↗</span></a></div></article>'
BAND='<section class="badge-band" aria-labelledby="badges-title"><div class="wrap"><h2 id="badges-title">Certified by AWS and ISC2</h2><ul class="badges">'+''.join(f'<li><a href="expertise.html#certifications">{badge(k,a)}</a></li>' for k,a in BADGES)+'</ul></div></section>'

DEGREES=[('engineering-management','Master of Engineering Management','','Project management, techno-economic analysis and systems, for engineers and scientists who lead technical work.','https://www.nmt.edu/academics/management/graduate.php','See the graduate program'),
('information-technology','B.S. in Information Technology','With honors','Computer science, management and engineering courses, with an emphasis on secure information systems and information assurance.','https://www.nmt.edu/academics/infotech.php','See the IT program'),
('management','B.S. in Management','With honors','Managing complex projects, with grounding in accounting, finance, logistics, marketing and human resources.','https://www.nmt.edu/academics/management/undergrad.php','See the management program'),
('business','A.S. in Business','With honors','How businesses and organizations work, as a two-year degree or a first step toward a bachelor’s.','https://catalog.nmt.edu/programs/AS-BUS','See the catalog entry')]
def shield(k,alt=''):
    w,h=Image.open(S/'degrees'/f'{k}.webp').size
    return f'<img src="assets/degrees/{k}.webp" alt="{alt}" width="{w}" height="{h}" decoding="async">'
BAND=BAND.replace('</ul></div></section>','</ul><h2 class="degrees-title">Four degrees from New Mexico Tech</h2><ul class="badges degree-row">'+''.join(f'<li><a href="about.html#education">{shield(k,t+(", with honors" if x else ""))}</a></li>' for k,t,x,*_ in DEGREES)+'</ul></div></section>')
EDU='<section class="section light" id="education"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Education</p><h2>Four degrees from New Mexico Tech.</h2></div><p>My degrees cover both technology and business. Each link goes to the school’s own page about the program as it’s taught today.</p></div><div class="degrees">'+''.join(f'<article class="card degree">{shield(k)}<div><h3>{t}</h3>'+(f'<p class="honors">{x}</p>' if x else '')+f'<p>{d}</p><a class="text-link" href="{u}" target="_blank" rel="noopener">{l}<span aria-hidden="true">↗</span></a></div></article>' for k,t,x,d,u,l in DEGREES)+'</div></div></section>'

MIL=[('personnel-information-systems-1995','Personnel Information Systems Management Specialist'),('cold-weather-course-1996','10th Mountain Division Cold Weather Course'),('combat-lifesaver-1996','Combat Lifesaver Course'),('personnel-systems-administration-1997','Personnel Systems Administration'),('unit-armorer-1997','Unit Armorer Course'),('work-center-supervisor-1998','Work Center Supervisor Course')]
MILSEC='<section class="section dark-section" id="military"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">U.S. Army</p><h2>Military Education &amp; Leadership Training</h2></div><p>Courses I completed while serving in the U.S. Army.</p></div><ul class="military">'+''.join(f'<li><img src="assets/military/{k}.webp" alt="" width="440" height="440" loading="lazy" decoding="async"><h3>{t}</h3><p>{k[-4:]}</p></li>' for k,t in MIL)+'</ul><p class="military-note">These are custom commemorative designs for courses I completed. They are not official Army-issued qualification badges.</p></div></section>'

FAMILY='<section class="section light" id="family"><div class="wrap"><article class="feature family"><img src="assets/orville/portrait.webp" alt="Sepia portrait of Orville F. Knisley in his Army uniform" width="1254" height="1254" loading="lazy" decoding="async"><div class="feature-text"><p class="feature-source">Family history</p><h2>Remembering my grandfather, Orville F. Knisley</h2><p>Private First Class Knisley served in the Pacific with the 96th Infantry Division in World War II. He was wounded on Okinawa on June 22, 1945, and received the Purple Heart. Three of his brothers were in the Army too.</p><a class="button button-primary" href="orville-knisley.html">Visit his memorial<span aria-hidden="true">↗</span></a></div></article></div></section>'
def memorial():
    h=(S/'orville/original.html').read_text()
    assert 'base64' not in h
    h=sub(h,'width="1536" height="709"','width="1015" height="709"')
    h=sub(h,'width:151.33005%;height:auto;left:-24.92611%;top:0','width:100%;height:auto;left:0;top:0')
    h=sub(h,'href="https://shaneknisley.com/"','href="index.html"',2)
    import orville_updates;h=orville_updates.apply(h)  # telegram and research findings
    u='https://shaneknisley.com/'
    return sub(h,'<style>',f'<link rel="canonical" href="{u}orville-knisley.html"><link rel="icon" href="assets/favicon.png"><meta property="og:type" content="website"><meta property="og:title" content="Orville F. Knisley | A Family Memorial"><meta property="og:description" content="In remembrance of a World War II infantryman of the 96th Infantry Division."><meta property="og:url" content="{u}orville-knisley.html"><meta property="og:image" content="{u}assets/orville/portrait-share.jpg">\n<style>')

POST='https://aws.amazon.com/blogs/publicsector/how-umiami-and-quantiphi-optimized-radiology-coding-with-amazon-bedrock/'
TITLE='How UMiami and Quantiphi optimized radiology coding with Amazon Bedrock'
def published(style=''): return f'''<section class="section light"{style}><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Published</p><h2>Writing about generative AI in healthcare.</h2></div><p>I helped co-author this article while I was a solutions architect at AWS, with Giorgia Rematska of Quantiphi and Rakesh Raghu of AWS.</p></div>
<article class="feature"><div class="feature-text"><p class="feature-source">AWS Public Sector Blog · September 28, 2026</p><h3>{TITLE}</h3><p>The University of Miami Health System’s radiology department and Quantiphi built a tool on Amazon Bedrock that suggests diagnosis codes. Radiologists review the suggestions and approve them.</p><a class="button button-primary" href="{POST}" target="_blank" rel="noopener">Read the article<span aria-hidden="true">↗</span></a></div>
<div class="feature-data"><p class="feature-title">Coding accuracy reported in the article</p><div class="meter"><p><span>Earlier tool</span><strong>58–77%</strong></p><div><i style="left:0;width:58%"></i><i class="range" style="left:58%;width:19%"></i></div></div><div class="meter new"><p><span>New tool</span><strong>About 92%</strong></p><div><i style="left:0;width:92%"></i></div></div></div></article></div></section>'''

def sub(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:80]); return h.replace(a,b)
up=R/'site';pv=R/'preview'
for o in(up,pv): shutil.rmtree(o,ignore_errors=True)
(up/'assets').mkdir(parents=True)
pages={}
for f in sorted(O.glob('*.html')):
    h=f.read_text();n=f.stem
    h=sub(h,'assets/site.css','assets/site-v9.css');h=sub(h,'assets/site.js','assets/site-v9.js')
    h=re.sub(r'<script src="/?assets/config\.js" defer></script>','',h)
    if '<meta property="og:url"' in h: h=h.replace('<meta property="og:url"','<meta property="og:image" content="https://shaneknisley.com/assets/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:url"',1)
    h=re.sub(r'(<section class="page-hero">)',lambda m:m[1]+RIDGE,h)
    h=sub(h,'</div></div><div class="wrap footer-bottom">',linkedin('','LinkedIn')+github('','GitHub')+'</div></div><div class="wrap footer-bottom">')
    h=sub(h,'<span class="monogram">SK<span>.</span></span>',LOGO,2)
    h=h.replace('shane-portrait.png','shane-portrait.webp')
    h=sub(h,'<a class="nav-cta"',linkedin('nav-linkedin','<span>LinkedIn</span>').replace('<a ','<a aria-label="LinkedIn" ')+'<a class="nav-cta"')
    if n=='index':
        h=sub(h,'<section class="hero">','<section class="hero">'+SCENE)
        for old,k in(('<span class="stack-icon">C</span>','cloud'),('<span class="stack-icon security">S</span>','shield'),('<span class="stack-icon intelligence">AI</span>','spark')):
            h=sub(h,old,re.sub('>(C|S|AI)<',lambda m:'>'+I[k]+'<',old))
        for t,k,c in(('Cloud &amp; infrastructure','cloud','blue'),('Cybersecurity &amp; compliance','shield',''),('Generative AI &amp; automation','spark','gold')):
            h=sub(h,f'<h3>{t}</h3>',f'<span class="tile {c}">{I[k]}</span><h3>{t}</h3>')
        h=sub(h,'<strong>4 AWS</strong><span>Credentials documented in résumé</span>','<strong>4 AWS</strong><span>Active certifications</span>')
        h=sub(h,'<section class="section light"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Expertise</p>',BAND+'<section class="section light"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Expertise</p>')
        for a in('investigation','compliance','atlas'):
            i=h.index(f'projects.html#{a}');j=h.rindex('<article class="card">',0,i);k=j+len('<article class="card">');h=h[:k]+ART[a]+h[k:]
        h=sub(h,'<section class="section dark-section">',SECTION+published(' style="padding-top:0"')+'<section class="section dark-section">')
    if n=='expertise':
        for t,k,c in(('Cloud architecture','cloud','blue'),('Security engineering','shield',''),('Governance &amp; assurance','eye','gold'),('Generative AI','spark','gold'),('Systems engineering','net','blue'),('Technical leadership','person','')):
            h=sub(h,f'<h2>{t}</h2>',f'<span class="tile {c}">{I[k]}</span><h2>{t}</h2>')
        i=h.index('<div class="credential-list">');j=h.index('</div></section><section class="cta-section">',i)
        m=DEGREES[0]
        h=h[:i]+'<div class="degrees">'+''.join(cert(k,a) for k,a in BADGES)+f'<article class="card degree cert">{shield(m[0])}<div><h3>{m[1]}</h3><p class="honors">New Mexico Tech</p><p>{m[3]}</p><a class="text-link" href="about.html#education">See all four degrees</a></div></article></div>'+h[j:]
        h=sub(h,'<section class="section dark-section">','<section class="section dark-section" id="certifications">')
    if n=='projects':
        h=sub(h,'<section class="section light">',published()+'<section class="section light" style="padding-top:0">')
        for a in ART:
            h=re.sub(rf'(<article id="{a}"[^>]*>)',lambda m:m[1]+ART[a],h);assert ART[a] in h
    if n=='about':
        h=sub(h,'<div class="timeline"><article><span class="timeline-date">From 2024</span>','<div class="timeline"><article><span class="timeline-date">Now</span><div><h3>MTSI</h3></div></article><article><span class="timeline-date">2024–2026</span>')
        h=sub(h,'View public résumé<span aria-hidden="true">↗</span></a>','View public résumé<span aria-hidden="true">↗</span></a>'+linkedin('button button-secondary','LinkedIn')+github('button button-secondary','GitHub'))
        h=sub(h,'<section class="cta-section">',EDU+MILSEC+FAMILY+'<section class="cta-section">')
        h=sub(h,'<br>B.S. Management</dd>','<br>B.S. Management<br>A.S. Business</dd>')
    if n=='resume':
        for k,a in BADGES: h=sub(h,f'<li>{a}</li>',f'<li><a href="{CERTS[k][1]}" target="_blank" rel="noopener">{a}</a></li>')
        i=h.index('<h2>Education</h2><ul>');j=h.index('</ul>',i)
        h=h[:i]+'<h2>Education</h2><ul>'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a>, New Mexico Tech{", with honors" if x else ""}</li>' for k,t,x,d,u,l in DEGREES)+h[j:]
        h=sub(h,'<h2>Selected professional experience</h2>','<h2>Selected professional experience</h2><article><h3>MTSI | Current</h3></article>')
        h=sub(h,'<h3>Partner solutions architecture | AWS</h3>','<h3>Partner solutions architecture | AWS, 2024–2026</h3>')
        h=sub(h,'<h2>Certifications</h2>',f'<h2>Publications</h2><article><h3><a href="{POST}" target="_blank" rel="noopener">{TITLE}</a></h3><p>AWS Public Sector Blog, September 28, 2026. Co-author with Giorgia Rematska and Rakesh Raghu.</p></article><h2>Certifications</h2>')
        h=sub(h,'<span>shaneknisley.com</span>','<span>shaneknisley.com</span>'+linkedin('','LinkedIn')+github('','GitHub'))
    if n=='contact': h=sub(h,'data-copy-email>Copy email</button></div>','data-copy-email>Copy email</button></div>'+'<div class="profiles">'+linkedin('text-link','LinkedIn')+github('text-link','GitHub')+'</div>')
    pages[n]=h;(up/f.name).write_text(h)
shutil.copyfile(O/'robots.txt',up/'robots.txt')
(up/'sitemap.xml').write_text(sub((O/'sitemap.xml').read_text(),'</urlset>','  <url><loc>https://shaneknisley.com/orville-knisley.html</loc></url>\n</urlset>'))
shutil.copyfile(S/'favicon.png',up/'assets/favicon.png');shutil.copyfile(S/'logo.svg',up/'assets/logo.svg');shutil.copyfile(S/'inter.woff2',up/'assets/inter.woff2')
(up/'assets/site-v9.css').write_text((O/'assets/site.css').read_text()+(S/'extra.css').read_text())
(up/'assets/site-v9.js').write_text((O/'assets/site.js').read_text()+(S/'extra.js').read_text())
shutil.copytree(S/'orville/img',up/'assets/orville');(up/'orville-knisley.html').write_text(memorial());shutil.copytree(S/'military',up/'assets/military');shutil.copytree(S/'degrees',up/'assets/degrees');shutil.copytree(S/'badges',up/'assets/badges',ignore=shutil.ignore_patterns('*.png'))
shutil.copyfile(S/'shane-portrait.webp',up/'assets/shane-portrait.webp')
if (S/'share.png').exists(): shutil.copyfile(S/'share.png',up/'assets/share.png')
(S/'share.html').write_text(f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="../site/assets/site-v9.css"><body style="margin:0"><section class="hero" style="width:1200px;height:630px;padding:84px 80px;box-sizing:border-box">{SCENE}<h1 style="font-size:92px;margin:0 0 18px">Shane Knisley</h1><p class="lead" style="font-size:36px;line-height:1.4;max-width:900px">Cloud architecture, security and applied AI</p></section>')
# preview: every page in one document, links switched in place
shutil.copytree(up,pv)
for f in pv.glob('*.*'): f.unlink()
main=lambda h:re.search(r'<main[^>]*>(.*)</main>',h,re.S)[1]
ix=pages['index'];a=ix.index('<main');b=ix.index('</main>')+7
(pv/'orville-knisley.html').write_text(sub(memorial(),'</body>','<script>document.addEventListener("click",e=>{const a=e.target.closest(\'a[href="index.html"]\');if(a){e.preventDefault();parent.postMessage("site-home","*")}})</script></body>'))
mains='<main id="main" tabindex="-1">'+''.join(f'<div data-page="{n}"{"" if n=="index" else " hidden"}>{main(h)}</div>' for n,h in pages.items())+'</main>'
router='''<script>{const pages=[...document.querySelectorAll('[data-page]')];
const show=(name,id)=>{const on=pages.find(p=>p.dataset.page===name)||pages[0];pages.forEach(p=>p.hidden=p!==on);
document.querySelectorAll('.nav a').forEach(a=>a.getAttribute('href')===on.dataset.page+'.html'?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
const t=id&&document.getElementById(id);t?t.scrollIntoView({behavior:'instant'}):scrollTo({top:0,behavior:'instant'})};
const fr=document.createElement('iframe');fr.title='Orville F. Knisley memorial';fr.style='position:fixed;inset:0;width:100%;height:100%;border:0;z-index:99;background:#fff';
addEventListener('message',e=>{if(e.data==='site-home'&&e.source===fr.contentWindow){fr.remove();document.documentElement.style.overflow='';show('index')}});
document.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.getAttribute('href')==='orville-knisley.html'){e.preventDefault();fr.src='orville-knisley.html';document.documentElement.style.overflow='hidden';document.body.append(fr);return}const m=a&&/^\\/?(\\w+)\\.html(?:\\?[^#]*)?(?:#(.*))?$/.exec(a.getAttribute('href'));if(m){e.preventDefault();show(m[1],m[2])}});
if(location.hash)show(location.hash.slice(1))}</script>'''
p=ix[:a]+mains+ix[b:].replace('</body>',router+'</body>')
p=re.sub(r'<title>.*?</title>','<title>Shane Knisley site refresh</title><meta name="claude:search" content="Preview of a refreshed personal portfolio site in navy and teal, with home, expertise, projects, about, resume and contact pages. Has a mountain scene, project illustrations and a clickable walk through the layers of a secure workload.">',p)
p=re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:[^>]*>|<meta name="(?:twitter:card|robots)"[^>]*>','',p)
p=p.replace('src="assets/site-v9.js" defer','src="assets/site-v9.js" defer')
(pv/'index.html').write_text(p)
