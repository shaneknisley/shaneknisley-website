"""Orville's Army records: the morning report exhibit, and what the National Archives' own text of its
digitized reels adds (searched December 2026 by service number). Applied after orville_updates.EDITS."""
import re,html
# The May 1944 staff list is headed "Pre-Pearl Harbor Fathers". Set to False to take the scan and every mention of that off the page.
SHOW_FATHERS_LIST=True
NARA='https://catalog.archives.gov/id/'
def page(reel,p): return f'{NARA}{reel}?objectPage={p}'
def s(*ns): return ''.join(f'<a class="source" href="#s{n}" aria-label="Source {n}">[{n}]</a>' for n in ns)
def link(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def ev(date,iso,title,text,unit=''): return f'<div class="event{unit}"><time datetime="{iso}">{date}</time><span class="node"></span><div class="event-content"><h3>{title}</h3><p>{text}</p></div></div>\n'
def row(a,b): return f'<div><dt>{a}</dt><dd>{b}</dd></div>'
def rec(h,p): return f'<article><h3>{h}</h3><p>{p}</p></article>\n'

def scan(show,w,ht,full,alt,caption,url):
    return f'''<figure class="archive-scan"><a class="scan-link" href="assets/orville/{full}" target="_blank" rel="noopener"><img src="assets/orville/{show}" width="{w}" height="{ht}" loading="lazy" decoding="async" alt="{alt}"></a><figcaption>{caption}<br><a class="archive-action" href="assets/orville/{full}" target="_blank" rel="noopener">Open the full-size scan ↗</a><a class="archive-action" href="{url}" target="_blank" rel="noopener">National Archives record ↗</a></figcaption></figure>'''

def doc(label,show,w,ht,full,alt,caption,url):
    """A document kept off the page: hovering over the link shows it, and a click or tap opens it."""
    e=html.escape
    return f'<a class="doc" href="assets/orville/{full}" target="_blank" rel="noopener" data-img="assets/orville/{show}" data-w="{w}" data-h="{ht}" data-alt="{e(alt)}" data-cap="{e(caption)}" data-nara="{e(url)}">{label}</a>'

CSS='''
.archive-route{list-style:none;margin:30px 0 34px;padding:0;display:grid;grid-template-columns:repeat(7,1fr)}.archive-route li{position:relative;padding:22px 10px 0 0;line-height:1.35;font-size:.88rem}.archive-route li::before{content:"";position:absolute;left:0;top:0;width:11px;height:11px;border-radius:50%;background:#9c713b;z-index:1}.archive-route li:not(:last-child)::after{content:"";position:absolute;left:0;top:5px;width:100%;height:1px;background:#b89c70}.archive-route strong,.archive-route span{display:block}.archive-route strong{font-weight:650}.archive-route span{color:#5a6258;font-size:.82rem}
@media(max-width:900px){.archive-route{display:block}.archive-route li{padding:0 0 16px 26px}.archive-route li:last-child{padding-bottom:0}.archive-route li::before{top:5px}.archive-route li:not(:last-child)::after{left:5px;top:5px;width:1px;height:100%}}
.report-entry{margin:30px 0 0}.archive-feature{margin-top:30px}.archive-scan img{height:auto;max-height:none}.archive-grid .archive-scan img{height:auto;max-height:none}.archive-grid{align-items:start}
.archive-transcript .decode div{grid-template-columns:minmax(110px,1fr) 1.5fr}.archive-transcript .decode dt{text-transform:none;letter-spacing:0;font-size:.88rem}
.night{list-style:none;margin:22px 0 0;padding:0;border-top:1px solid #c8bdab}.night li{display:grid;grid-template-columns:210px 1fr;gap:6px 26px;padding:16px 0;border-bottom:1px solid #c8bdab}.night time,.night .when{font-weight:700;font-size:.92rem}.night p{margin:0;font-size:.97rem}.night .own{background:#f7f2e5;box-shadow:0 0 0 14px #f7f2e5;margin:14px 0;border-bottom:0}
.archive-section .subheading{margin-top:52px}.archive-section .subheading+p{max-width:950px}
.doc{display:inline-flex;align-items:center;gap:8px;padding:7px 13px;margin:4px 8px 4px 0;border:1px solid #b99a6b;background:#fffdf7;color:#75511f;font-size:.88rem;font-weight:650;text-decoration:none;line-height:1.3}.doc::before{content:"";width:11px;height:14px;border:1.5px solid currentColor;background:linear-gradient(currentColor,currentColor) 50% 35%/5px 1.5px no-repeat,linear-gradient(currentColor,currentColor) 50% 70%/5px 1.5px no-repeat;flex:none}.doc:hover,.doc:focus-visible{background:#75511f;color:#fff}.docs{margin:14px 0 0}
.doc-peek{position:fixed;z-index:60;width:min(520px,44vw);padding:10px;background:#fffdf7;border:1px solid #9c713b;box-shadow:0 14px 40px rgba(23,37,30,.35);pointer-events:none}.doc-peek img{display:block;width:100%;height:auto;max-height:62vh;object-fit:contain;background:#d9d6cc}.doc-peek span{display:block;margin-top:7px;font-size:.8rem;color:#5a6258}
.doc-view{width:min(1040px,94vw);max-width:none;max-height:94vh;padding:0;border:0;background:#fffdf7;color:#222a24;overflow:auto}.doc-view::backdrop{background:rgba(23,37,30,.82)}.doc-view img{display:block;width:100%;height:auto;background:#d9d6cc}.doc-view .bar{position:sticky;top:0;z-index:1;display:flex;justify-content:flex-end;padding:8px;background:#17251e}.doc-view button{font:inherit;padding:8px 18px;border:1px solid #d6b981;background:transparent;color:#f5f2e9;cursor:pointer}.doc-view .cap{padding:16px 20px 22px}.doc-view .cap p{margin:0 0 10px}.doc-view .cap a{margin-right:18px}
@media(max-width:730px){.night li{grid-template-columns:1fr}.archive-transcript .decode div{grid-template-columns:1fr;gap:2px}.archive-scan img{max-height:none}}
'''

DOC_JS='''<script>(function(){var docs=[].slice.call(document.querySelectorAll('a.doc'));if(!docs.length||!window.HTMLDialogElement)return;
var peek=document.createElement('div');peek.className='doc-peek';peek.hidden=true;peek.innerHTML='<img alt=""><span>Click to open</span>';document.body.appendChild(peek);var pi=peek.firstChild,timer;
var dlg=document.createElement('dialog');dlg.className='doc-view';dlg.innerHTML='<div class="bar"><button type="button">Close</button></div><img alt=""><div class="cap"><p></p><a target="_blank" rel="noopener">Open the full-size scan ↗</a><a target="_blank" rel="noopener">National Archives record ↗</a></div>';document.body.appendChild(dlg);var di=dlg.querySelector('img'),dl=dlg.querySelectorAll('.cap a');
function fill(i,a){i.width=a.dataset.w;i.height=a.dataset.h;i.src=a.dataset.img}
function hide(){clearTimeout(timer);peek.hidden=true}
function place(a){fill(pi,a);peek.hidden=false;var r=a.getBoundingClientRect(),w=peek.offsetWidth,h=peek.offsetHeight,x=r.right+14;if(x+w>innerWidth-10)x=Math.max(10,r.left-w-14);if(x<=10&&r.left<w+24)x=innerWidth-w-10;var y=Math.min(Math.max(10,r.top+r.height/2-h/2),innerHeight-h-10);if(x<r.right&&x+w>r.left)y=r.top-h-10>10?r.top-h-10:Math.min(r.bottom+10,innerHeight-h-10);peek.style.left=x+'px';peek.style.top=Math.max(10,y)+'px'}
docs.forEach(function(a){if(matchMedia('(hover:hover)').matches){a.addEventListener('mouseenter',function(){clearTimeout(timer);timer=setTimeout(function(){place(a)},120)});a.addEventListener('mouseleave',hide)}
a.setAttribute('aria-haspopup','dialog');a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();hide();fill(di,a);di.alt=a.dataset.alt;dlg.querySelector('.cap p').innerHTML=a.dataset.cap;dl[0].href=a.href;dl[1].href=a.dataset.nara;dlg.showModal();dlg.scrollTop=0})});
addEventListener('scroll',hide,{passive:true});dlg.querySelector('button').addEventListener('click',function(){dlg.close()});dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()})})();</script>'''

def archive_section():
    entry=scan('morning-report-entry.webp',1390,834,'morning-report-1945-06-22.jpg',
      'Handwritten morning report entry: Knisley Orville F., 35881648, PFC, 504. LWA duty to hospital. Place of casualty vicinity Ozato, Okinawa. Below it, the record of events: enemy night infiltration stopped with no change in positions, 2 enlisted men lightly wounded in action.',
      '<strong>Orville’s entry, and what happened that day.</strong> Detail of the Company M morning report for June 22, 1945. Private Dudley A. Mallory, listed beneath him, was the other man wounded.',page(720809679,779))
    full=scan('morning-report-web.webp',1100,2295,'morning-report-1945-06-22.jpg',
      'The complete one-page Company M, 382nd Infantry morning report for June 22, 1945, handwritten and signed by Captain William G. Procknow',
      '<strong>The whole report.</strong> One handwritten page, signed by Capt. William G. Procknow. National Archives, Record Group 64, June 1945, roll 402.',page(720809679,779))
    promo=doc('Promotion report','promotion-report-web.webp',1100,1171,'promotion-report-1945-06-05.jpg',
      'Part of the June 5, 1945 Company M morning report, listing Knisley Orville F. among privates appointed to the grade of private first class',
      '<strong>June 5, 1945: promoted.</strong> Orville is twelfth on this page. The last lines read “Above 42 EM appointed to grade of Private 1st Class.”',page(720809679,758))
    sail=doc('Sailing list','sailing-roster-web.webp',1100,827,'sailing-roster-1945-02.jpg',
      'Top of a February 1945 sailing list from the Fort Lawton Staging Area marked secret, with Knisley, Orville F., Pvt, on line 4',
      '<strong>February 1945: going overseas.</strong> Orville is number 4. To keep the voyage secret, the list gives the ship only as “SE 36” and the destination only as “IRON”.',page(709221688,1083))
    journal=doc('Regiment’s journal, June 22','unit-journal-web.webp',1200,1550,'unit-journal-1945-06-22.jpg',
      'Typed unit journal of the 382nd Infantry for June 22, 1945, with eight timed entries from 0010 to 1650',
      '<strong>The regiment’s journal for June 22, 1945.</strong> The full-size scan also shows the last entries for June 21. National Archives, 96th Infantry Division operations reports.',page(404397618,409))
    bn21=doc('Battalion journal, June 21','battalion-journal-june-21-web.webp',1100,1236,'battalion-journal-1945-06-21-22.jpg',
      'Typed journal report of Headquarters, 3rd Battalion, 382nd Infantry, vicinity Aragachi, June 21, 1945, 81st day of operations',
      '<strong>June 21, the 81st day.</strong> “There were considerable infiltration attempts during the night. Received sniper fire from flanks and in Aragachi.”',page(404399903,714))
    bn22=doc('Battalion journal, June 22','battalion-journal-june-22-web.webp',1100,1236,'battalion-journal-1945-06-21-22.jpg',
      'Typed journal report of Headquarters, 3rd Battalion, 382nd Infantry, vicinity Aragachi, June 22, 1945, 82nd day of operations',
      '<strong>June 22, the 82nd day.</strong> “Received considerable amount of sniper fire from behind the lines both day and night.”',page(404399903,714))
    fort=doc('Fort Thomas roster','fort-thomas-roster-web.webp',1100,574,'fort-thomas-roster-1944-01-05.jpg',
      'Part of a roster of men reporting to the Fort Thomas, Kentucky reception center on January 5, 1944. Number 12, among men arriving at 11:20 a.m., reads Kinsley, Orville F., 35881648',
      '<strong>January 5, 1944: his first day.</strong> Orville is number 12, one of the men who arrived at 11:20 a.m. The clerk typed “Kinsley,” but the serial number is his.',page(460236106,602))
    croft=doc('Camp Croft arrival list','camp-croft-arrival-web.webp',1100,1040,'camp-croft-arrival-1944-01-19.jpg',
      'Part of Special Orders 16, Camp Croft, South Carolina, January 19, 1944. To Company D, 27th Infantry Training Battalion, under Truck Drivers: Knisley, Orville F., 35881648',
      '<strong>January 18, 1944: arriving at Camp Croft.</strong> Orville is under “Truck Drivers” in the right-hand column. He came from Fort Thomas and joined Company D, 27th Infantry Training Battalion.',page(461328010,105))
    chauf=doc('Chauffeur training order','chauffeur-order-web.webp',1100,469,'chauffeur-order-1944-02-11.jpg',
      'Part of Camp Croft Special Orders 36. Under From Company D, 27th Infantry Training Battalion, Class 48, Chauffeur Training, the third name in the right-hand column is Knisley, Orville F., 35881648',
      '<strong>February 1944: chauffeur training.</strong> Orville is third in the right-hand column, in Class 48. The date is on the first page of the order, which is not shown here.',page(462674133,63))
    staff=doc('Training staff list','training-staff-list-web.webp',1100,796,'training-staff-list-1944-05-20.jpg',
      'Part of Special Orders 121, Camp Croft, South Carolina, May 20, 1944. Under Pre-Pearl Harbor Fathers, to Company C, 28th Infantry Training Battalion: Knisley, Orville F., 35881648, Pvt, 345',
      '<strong>May 20, 1944: joining the training staff.</strong> Orville is second on the list, moving to Company C, 28th Infantry Training Battalion as “Trainer Cadre Repl,” or replacement.',page(472978603,283)) if SHOW_FATHERS_LIST else ''
    fathers=' on a list headed “Pre-Pearl Harbor Fathers.” That was the wartime term for men who already had children when the country entered the war' if SHOW_FATHERS_LIST else ' there from May 20'
    pac=doc('Orders for the Pacific','pacific-orders-web.webp',1100,975,'pacific-orders-1944-12-21.jpg',
      'Part of Special Orders 305, Infantry Replacement Training Center, Camp Croft, South Carolina, December 21, 1944. Line 15 reads Knisely, Orville F., 35881648, Pvt, C 27, 11 days delay, report 8 Jan 45',
      '<strong>December 21, 1944: orders for the Pacific.</strong> Orville is number 15, with 11 days’ leave before he had to be at Fort Ord. Harold R. Taylor is next, at 16. The long diagonal lines are pencil marks across the whole page.',page(577905749,2140))
    dep=doc('Transfer list','transfer-list-web.webp',1100,1424,'transfer-list-1945-03-27.jpg',
      'Page 5 of Transfer List 7, a typed list of privates numbered 194 to 241. The last line reads 241, Knisely, Orville F, 35881648, 345',
      '<strong>March 27, 1945: waiting for a unit.</strong> Orville is number 241, on the last line. His surname is misspelled “Knisely,” but the serial number is his. The date and depot come from the list’s heading page, which is not shown here.',page(714571409,2203))
    may=doc('Company M orders','company-m-orders-web.webp',1100,800,'company-m-orders-1945-05-01.jpg',
      'Part of Special Orders 32, Headquarters 382nd Infantry, May 1, 1945. Under Company M continued, all in grade of private: Knisley, Orville F, 35881648, 345, 345',
      '<strong>May 1, 1945: Company M.</strong> The earliest record found so far that places him in the company. Orville is second from the bottom of the Company M list.',page(719524536,1594))
    ph=doc('The full Purple Heart orders','purple-heart-orders-web.webp',1100,1430,'purple-heart-orders-1945-07-03.jpg',
      'General Orders Number 440, Headquarters 96th Infantry Division, July 3, 1945, Award of the Purple Heart. The last of 42 names is Pfc Orville F. Knisley, 35881648, Inf, 22 Jun 45',
      '<strong>The original order.</strong> General Orders No. 440, page 1. Orville’s is the last name on the page. National Archives, Army General Orders.',page(467276534,104))
    phline=scan('purple-heart-entry.webp',1660,215,'purple-heart-orders-1945-07-03.jpg',
      'Close-up of the last lines of the order: Pfc Orville F. Knisley, 35881648, Inf, 22 Jun 45',
      '<strong>His line.</strong> “Pfc Orville F. Knisley, 35881648, Inf, 22 Jun 45.”',page(467276534,104))
    decode=''.join(row(a,b) for a,b in [
      ('“35881648 PFC 504”','His Army serial number, his rank, and his job: ammunition bearer.'),
      ('“LWA”','Lightly wounded in action.'),
      ('“Dy to Hosp LD”','Moved from duty to a hospital, in the line of duty.'),
      ('“Hosp (unknown)”','The company did not know which hospital he had been taken to.'),
      ('“Place of casualty vic. Ozato Okinawa I.”','He was wounded near the village of Ozato, on Okinawa Island.'),
      ('“Dy HMG 504”','His duty was ammunition bearer for the heavy machine guns. The man listed above him was with the 81 mm mortars.'),
      ('“2 EM LWA”','Two enlisted men lightly wounded in action: Orville and Private Mallory, who stayed on duty.')])
    return f'''<section class="section archive-section" id="original-records"><div class="wrap">
<p class="eyebrow">From the National Archives</p><h2>The day he was wounded, in his company’s own words.</h2>
<p class="section-lead">Every Army company filled in a morning report each day. This is Company M’s for June 22, 1945. It names Orville, and it says what happened: “Enemy night infiltration stopped with no change in positions. 2 EM LWA.”{s(21)}</p>
<div class="report-entry">{entry}</div>
<div class="archive-feature">{full}<div class="archive-transcript"><p class="eyebrow">How to read it</p><h3>What the shorthand means</h3>
<dl class="decode">{decode}</dl>
<p class="small">One abbreviation in his entry, “CIP”, has not been identified. The report does not describe the wound.{s(21,30)}</p>
<p>That day the company had 6 officers and 155 enlisted men on its rolls. Of those, 4 officers and 140 enlisted men were present for duty.{s(21)}</p></div></div>
<h3 class="subheading" id="that-night">The night of June 21–22</h3>
<p>His regiment and battalion kept their own journals. Read beside the morning report, they show what Company M was facing.</p>
<ul class="night">
<li><span class="when">June 21, daytime</span><p>The 3rd Battalion clears out bypassed positions near Aragachi and closes more than 80 caves. Enemy soldiers had already tried to slip through its lines the night before.{s(39,40,41)}</p></li>
<li><time datetime="1945-06-22T00:10">12:10 a.m.</time><p>Division headquarters sends a warning. A prisoner says Japanese soldiers have been ordered to slip north through American lines in twos and threes, dressed as civilians and carrying grenades.{s(39)}</p></li>
<li class="own"><span class="when">Overnight</span><p><strong>Company M stops an enemy night infiltration and holds its positions. Two of its men are wounded. One is Orville.</strong>{s(21)}</p></li>
<li><time datetime="1945-06-22T07:00">7:00 a.m.</time><p>The regiment reports the night’s activity. The 3rd Battalion killed 29 enemy soldiers and captured 5.{s(39)}</p></li>
<li><time datetime="1945-06-22T11:00">11:00 a.m.</time><p>Word reaches the regiment that the Okinawa campaign has been declared officially over, “after 82 days of the fiercest fighting in the Pacific.”{s(39)}</p></li>
<li><time datetime="1945-06-22T14:30">2:30 p.m.</time><p>The regiment reports “few” casualties from gunfire near Hills 81 and 85, “probably friendly.” It does not name the men or their units.{s(39)}</p></li>
<li><time datetime="1945-06-22T16:50">4:50 p.m.</time><p>The danger has not passed. The battalion reports sniper fire from caves, and from infiltrators who came through the lines during the night.{s(39)}</p></li>
</ul>
<p class="archive-note">The report covers the whole day and gives no hour for his wound. Because it lists the two wounded men with the night infiltration, that is most likely when he was hit.</p>
<p>Journals filed that day, in the wartime language of 1945. They do not name Orville. On June 22 his battalion rated its own morale and combat efficiency “excellent.”{s(39,40)}</p>
<p class="docs">{journal}{bn21}{bn22}</p>
<h3 class="subheading" id="purple-heart">His Purple Heart orders</h3>
<div class="report-entry" style="max-width:830px">{phline}</div><p style="margin-top:24px">On July 3, 1945, eleven days after he was wounded, Headquarters, 96th Infantry Division issued General Orders No. 440. It awards the Purple Heart “for wounds received in action against the enemy on Okinawa, Ryukyu Islands,” and gives June 22, 1945, as the date of Orville’s wound. The telegram to Edna is dated July 26. Two copies of the order survive at the National Archives.{s(38)}</p><p class="docs">{ph}</p>
<h3 class="subheading" id="name-records">Two years, traced through Army paperwork</h3>
<p>Each step below comes from a record that names him. Point to a document to see it, or tap it to open it.</p>
<ul class="archive-route" aria-label="Places named in his records"><li><strong>Fort Thomas</strong><span>Kentucky</span></li><li><strong>Camp Croft</strong><span>South Carolina</span></li><li><strong>Fort Ord</strong><span>California (ordered)</span></li><li><strong>Fort Lawton</strong><span>Washington</span></li><li><strong>Saipan</strong><span>Replacement depot</span></li><li><strong>Okinawa</strong><span>Company M</span></li><li><strong>Camp Atterbury</strong><span>Indiana</span></li></ul>
<div class="archive-records">
{rec('January 1944: Fort Thomas to Camp Croft',f'He reported to Fort Thomas, Kentucky, at 11:20 on the morning of January 5. Orders sent him to the infantry training center at Camp Croft, South Carolina, where he joined Company D, 27th Infantry Training Battalion on January 18 as a truck driver.{s(23,42)}</p><p class="docs">{fort}{croft}')}
{rec('February 1944: chauffeur training',f'On February 13 he moved to Company B with the camp’s chauffeur trainees, as part of Class 48. He had driven a light truck before the war.{s(24)}</p><p class="docs">{chauf}')}
{rec('February 27 to March 5, 1944: a week’s leave',f'He had a seven-day furlough, seven weeks after entering the Army. {link(page(462673132,976),"Leaving ↗")} · {link(page(465614627,529),"Returning ↗")}{s(43)}')}
{rec('May 1944: assigned to the training staff',f'Camp Croft moved him to the group that replaced its training staff, in Company C, 28th Infantry Training Battalion. The order puts him{fathers}. He stayed at the camp for the rest of the year.{s(44)}</p><p class="docs">{staff}')}
{rec('October 1944: two weeks’ leave',f'He began a 14-day furlough on October 2 and was back on duty by October 16. {link(page(570997250,2087),"Leaving ↗")} · {link(page(570997250,2156),"Returning ↗")}{s(45)}')}
{rec('December 1944: orders for the Pacific',f'He was released from Camp Croft on December 22 with 11 days’ leave plus travel time, and told to report to Fort Ord, California, by noon on January 8. The dates would have let him spend Christmas at home. Harold R. Taylor, from the same company, is on the next line of the order.{s(47)}</p><p class="docs">{pac}')}
{rec('February 1945: going overseas',f'He sailed from the Fort Lawton staging area, near Seattle. To keep the voyage secret, the list gives the ship only as “SE 36” and the destination only as “IRON.” Harold Taylor is on the same list.{s(22,46)}</p><p class="docs">{sail}')}
{rec('March 27, 1945: replacement depot',f'A transfer list places him with the 23rd Replacement Depot, which had moved to Saipan in February. {s(25,28)}</p><p class="docs">{dep}')}
{rec('May 1, 1945: Company M',f'Regimental orders list him in Company M. His battalion had received 253 replacements around April 27 and 53 more by May 1. He was most likely one of them. {s(26,40)}</p><p class="docs">{may}')}
{rec('June 5, 1945: promoted',f'He was one of 42 Company M men made private first class that day. Four of them, Norbert W. Kaltz, Duane G. Keetch, Gerald R. Kennell and Robert F. King, had been on his page of the March transfer list too.{s(25,26,29)}</p><p class="docs">{promo}')}
</div><p class="archive-note">Most of the 1944 records and some unit reports were read in the National Archives’ computer-made text of the scans, which contains small misreadings. Dates and names were compared between copies where more than one survives. Records from 1945 may still be missing from that text.</p>
</div></section>'''

def apply_records(h):
    def rep(a,b,n=1):
        nonlocal h
        assert h.count(a)==n,(h.count(a),a[:110]); h=h.replace(a,b)
    def event(title,new):
        nonlocal h
        m=re.findall(r'<div class="event[^"]*"><time[^\n]*?<h3>'+re.escape(title)+r'</h3>.*?</div></div>\n?',h)
        assert len(m)==1,(title,len(m)); h=h.replace(m[0],new)
    rep('</style>',CSS+'</style>')
    rep('Read his original Army records','See the report from the day he was wounded')
    # his job and joining date
    rep('so he most likely supplied one of those crews.','and the June 22 morning report places him with the heavy machine guns.'+s(21))
    rep('Newly located Army special orders name him in Company M by May 1, 1945. His exact joining date is still unconfirmed.','Army orders name him in Company M by May 1, 1945, and he most likely joined within the few days before.')
    # brothers
    rep('Listed at Camp Carson, Colorado.</p>',f'Listed at Camp Carson, Colorado.</p><p><strong>In Army records:</strong> Clifford F. Knisley, a medic. He joined the 10th Light Division at Camp Hale, Colorado, in October 1943, then served with the 90th Infantry Regiment’s medical detachment at Camp Carson. He was a technician fourth grade by May 30, 1944.{s(48)}</p>')
    rep('Wife: Irene.</p>',f'Wife: Irene.</p><p><strong>In Army records:</strong> A railroad soldier. He joined the 728th Railway Operating Battalion by January 1943 and was in England with its Company A in April 1944.{s(49)}</p>')
    rep('Entered the Army in September 1940.</p>',f'Entered the Army in September 1940.</p><p><strong>In Army records:</strong> Edwin E. Knisley, Company C, 358th Infantry, 90th Division. Wounded in Normandy on June 12, 1944, and back with his company on August 12.{s(50)}</p>')
    a='Edwin’s address, APO 90 at Fort Dix, New Jersey, suggests the clipping’s date: APO 90 served the 90th Infantry Division, which had fully arrived at Fort Dix by January 8, 1944, and sailed from New York on March 23. '
    rep(a,'The brothers’ records narrow the clipping’s date. Edwin joined his regiment at Fort Dix on January 15, 1944, Orville reached Camp Croft on January 18, and Edwin’s division sailed from New York on March 23. '+s(42,50))
    rep('most likely from January to March 1944. The publication','most likely from mid-January to late March 1944. The publication')
    rep('<div class="family-followup"><h3>After the war',f'''<div class="family-followup"><h3>Edwin: wounded in Normandy a year before Orville</h3><p>On June 12, 1944, six days after D-Day, Company C of the 358th Infantry attacked the village of Etienville. Patrols fought their way through but had to pull back because no reinforcements were available. Four of the company’s men were killed and 18 were wounded, Edwin among them. Hospital records describe a shrapnel wound to his left knee.{s(50)}</p><p>He returned to his company in France on August 12. On September 1 the regiment awarded him the Combat Infantryman Badge, effective July 1, 1944. Orville would earn the same badge on the other side of the world.{s(50)}</p></div>
<div class="family-followup"><h3>After the war''')
    rep('These records identify service eras, not specific deployments or battles. ','')
    rep('a likely match to the brother in the clipping.','and his Army records confirm the middle initial.')
    # timeline
    event('Fort Thomas, Kentucky',ev('5 Jan 1944','1944-01-05','Fort Thomas, Kentucky','Reported to the Army reception center with other men inducted at Cincinnati on December 15.'+s(23)))
    event('Camp Croft, South Carolina',ev('18 Jan 1944','1944-01-18','Camp Croft, South Carolina','Joined the 27th Infantry Training Battalion at the Army’s infantry training center. He would be based here for the rest of the year.'+s(42,14)))
    event('Chauffeur training, Class 48',ev('13 Feb 1944','1944-02-13','Chauffeur training','Moved to Company B with the camp’s chauffeur trainees, which fits his civilian work as a truck driver.'+s(24))
      +ev('27 Feb – 5 Mar 1944','1944-02-27','A week’s leave','A seven-day furlough from Camp Croft.'+s(43))
      +ev('20 May 1944','1944-05-20','Assigned to the training staff','Moved into Camp Croft’s training staff replacements'+(', on a list of men who were fathers before Pearl Harbor.' if SHOW_FATHERS_LIST else '.')+s(44))
      +ev('12 Jun 1944','1944-06-12','His brother Edwin is wounded in Normandy','Edwin was hit by shrapnel near Etienville, France, with the 358th Infantry.'+s(50),' unit')
      +ev('2–16 Oct 1944','1944-10-02','Two weeks’ leave','A 14-day furlough from Camp Croft.'+s(45)))
    a='<div class="event"><time datetime="1945-02-09">'
    rep(a,ev('22 Dec 1944','1944-12-22','Orders for the Pacific','Released from Camp Croft with leave over Christmas, and told to report to Fort Ord, California, by January 8.'+s(47))+a)
    event('23rd Replacement Depot',ev('27 Mar 1945','1945-03-27','Waiting on Saipan','A transfer list places him with the 23rd Replacement Depot, which had moved to Saipan in February. By then the 96th Division was leaving the Philippines for Okinawa.'+s(25,28,51)))
    event('Battle of Okinawa begins',ev('1 Apr 1945','1945-04-01','Battle of Okinawa begins','The 96th Division landed on the first day. Orville was not yet with it.'+s(2,3,25),' unit'))
    event('Documented in Company M, 382nd Infantry',ev('1 May 1945','1945-05-01','In Company M, 382nd Infantry','Regimental orders list him in Company M. His battalion had just received more than 300 replacements, and he was most likely one of them.'+s(26,40)))
    event('Wounded in action on Okinawa',f'<div class="event wounded"><time datetime="1945-06-22">22 Jun 1945</time><span class="node"></span><div class="event-content"><h3>Wounded in action on Okinawa</h3><p>Lightly wounded near Ozato as Company M stopped an enemy night infiltration, and taken to a hospital. {s(21,1,15)} <a href="#original-records">See the report.</a></p></div></div>\n')
    a='<div class="event"><time datetime="1945-07-26">'
    rep(a,ev('3 Jul 1945','1945-07-03','Awarded the Purple Heart','General Orders No. 440, Headquarters, 96th Infantry Division.'+s(38))+a)
    # Okinawa: the photo is stored with the site, and the map opens from a closed panel
    a=re.search(r'<img src="https://upload\.wikimedia.*?</div><figcaption>Ruins.*?\(public domain\)\.',h,re.S).group(0)
    rep(a,'<img src="assets/orville/shuri-castle-1945.jpg" width="800" height="651" loading="lazy" decoding="async" alt="Black-and-white photograph of the ruins of Shuri Castle and the surrounding city in 1945"><figcaption>Ruins of Shuri Castle and the surrounding city, 1945. U.S. Marine Corps photograph 127-GW-642-124370, National Archives, from the copy held by the Okinawa Prefectural Archives.')
    rep('Shuri Castle ruins, May 1945 — U.S. Navy archival photograph','Shuri Castle ruins, 1945 — U.S. Marine Corps photograph')
    rep('public-domain image hosted on Wikimedia Commons.','public-domain image, from the copy on Wikimedia Commons.')
    import orville_map
    rep('</style>',orville_map.CSS+'</style>')
    rep('<h3 class="subheading">The 96th Division’s battle history</h3>',orville_map.section(s)+'\n<h3 class="subheading">The 96th Division’s battle history</h3>')
    rep('</body>',orville_map.JS+DOC_JS+'</body>')
    a=re.search(r'Orville is documented in Company M by May 1, 1945\. Earlier.*?</p>',h).group(0)
    rep(a,f'on March 27 Orville was still at a replacement depot, so he missed the landings on April 1. He most likely joined between about April 27 and May 1. The fighting from May 10 onward came during his time with the company, but these records do not say what he did in each battle.{s(25,26,40)}</p>')
    a=re.search(r'<p><strong>Where his battalion was\.</strong>.*?</p></div>',h,re.S).group(0)
    rep(a,f'''<p><strong>What happened.</strong> His company’s morning report says he was lightly wounded near Ozato as Company M stopped an enemy infiltration during the night. He was serving with the heavy machine guns. Hours later, his regiment was told that the campaign was over. <a href="#original-records">Read the report and the story of that night.</a>{s(21,39)}</p><p>The records found so far do not describe the wound or name the hospital.</p></div>''')
    a=re.search(r'<p><strong>Was Orville there\?</strong>.*?</div></div>\n</div></section>',h,re.S).group(0)
    rep(a,f'''<p><strong>Was Orville there?</strong> No. He was training at Camp Croft while the division fought on Leyte, and reached the Pacific on February 16, 1945, after it had been relieved there. He was still at a replacement depot when it left the Philippines.{s(1,2,25,45,51)}</p><p>His Philippine Liberation Ribbon most likely comes from later. The division went to Mindoro, in the Philippines, after Okinawa, and 30 days of service in the islands could qualify. No record found yet shows when he rejoined it.{s(20,51)}</p></div></div>
</div></section>''')
    rep('Recognizes combat wounds; his record documents Okinawa, June 22, 1945.','Awarded July 3, 1945, for wounds received on Okinawa on June 22.'+s(38))
    # what is still open
    rep('His discharge, family telegram and newly located Army records give a much stronger foundation. These are the next avenues for questions that remain unresolved.','Four questions are still open: what his wound was, which hospital treated him, when he returned to duty, and which ship took him overseas. These are the best places to look.')
    a=re.search(r'<p>The June 22 wound report and June 5 promotion report have been located\..*?</p>',h).group(0)
    rep(a,'<p>The reports for June 5 and June 22 have been found. Later ones, from late June through December 1945, could show when he returned to duty and where.</p>')
    a=re.search(r'<article class="research-item"><h3>382nd Infantry operations records</h3>.*?</article>\n',h,re.S).group(0)
    rep(a,f'<article class="research-item"><h3>His Army personnel file</h3><p>Anyone can request it from the National Archives. A 1973 fire destroyed most Army files from this period, so it may not survive, but pay and medical records sometimes do.</p><a href="https://www.archives.gov/veterans/military-service-records" target="_blank" rel="noopener">Request service records ↗</a></article>\n')
    a=re.search(r'<article class="research-item"><h3>Original regimental messages</h3>.*?</article>',h,re.S).group(0)
    rep(a,f'<article class="research-item"><h3>His battalion’s journal</h3><p>The 3rd Battalion’s journal follows the whole Okinawa campaign day by day. It does not name Orville, but it describes what his battalion was doing from the day he arrived.</p>{link(page(404399903,714),"Read June 21 and 22 ↗")}<br>{link(page(404399903,637),"Start from the beginning ↗")}</article>')
    # bibliography
    def src(n,t,p,u): return f'<li id="s{n}"><span class="number">{n}</span><div><strong>{link(u,t)}</strong><p>{p}</p></div></li>\n'
    rep('; original Purple Heart orders and hospital admission information are not yet located','')
    rep('Identifies Orville by name and serial, rank, military occupation, casualty status and vicinity of Ozato.','Names Orville, gives his rank, job, wound status and place of casualty, and records the enemy night infiltration.')
    rep('February 1944, Chauffeur Training Class 48, object 63.','Camp Croft Special Orders No. 36, February 11, 1944, object 63. Moves chauffeur trainees, including Orville from Company D, to Company B on February 13.')
    J='Read in the National Archives’ text of the scan.'
    new=[(38,'NARA — General Orders No. 440, 96th Infantry Division','July 3, 1945. Award of the Purple Heart. Army General Orders, object 104; '+link(page(404359442,730),'second copy')+' in the division’s operations reports, object 730. The first copy was read from the scan shown on this page.',page(467276534,104)),
    (39,'NARA — 382nd Infantry unit journal, June 21–23, 1945','Object 409, continuing on 410. The page shown here was read from the scan.',page(404397618,409)),
    (40,'NARA — 3rd Battalion, 382nd Infantry journal','June 21–22 is object 714. Replacements are recorded on objects '+link(page(404399903,671),'671')+' and '+link(page(404399903,674),'674')+'. The page shown here was read from the scan.',page(404399903,714)),
    (41,'NARA — 382nd Infantry Unit Reports No. 82 and 83','June 21 and '+link(page(404399903,311),'June 22, 1945')+'. '+J,page(404399903,294)),
    (42,'NARA — Camp Croft Special Orders No. 16, January 19, 1944','Object 105. His transfer from Fort Thomas is in '+link(page(460236106,274),'Special Orders No. 12')+' of January 14. Read from the scan shown on this page.',page(461328010,105)),
    (43,'NARA — Company B, 27th Infantry Training Battalion morning reports','February 27, 1944, and '+link(page(465614627,529),'March 5, 1944')+'. '+J,page(462673132,976)),
    (44,'NARA — Camp Croft Special Orders No. 121, May 20, 1944','Object 283. Read from the scan'+(' shown on this page.' if SHOW_FATHERS_LIST else '.'),page(472978603,283)),
    (45,'NARA — Company C, 27th Infantry Training Battalion morning reports, October 1944','October 2 and '+link(page(570997250,2156),'October 16')+'. '+J,page(570997250,2087)),
    (46,'NARA — Company C, 27th Infantry Training Battalion morning report, December 5, 1944','New job codes for Orville and Harold R. Taylor. '+J,page(577905749,405)),
    (47,'NARA — Camp Croft Special Orders No. 305, December 21, 1944','Paragraph 6. Carried out in the '+link(page(577905749,426),'December 22 morning report')+'. The order was read from the scan shown on this page.',page(577905749,2140)),
    (48,'NARA — Clifford F. Knisley, morning reports','Transfer to the 10th Light Division, October 4, 1943; '+link(page(473580020,702),'promotion, May 30, 1944')+'. Matched by serial number. '+J,page(453046721,952)),
    (49,'NARA — Wesley H. Knisley, 728th Railway Operating Battalion','January 1943 record of assignment; '+link(page(469563401,858),'Company A morning report, England, April 27, 1944')+'. Matched by serial number. '+J,page(439746256,19)),
    (50,'NARA — Edwin E. Knisley, 358th Infantry','Company C, June 12, 1944, continued on '+link(page(478565294,442),'object 442')+'; '+link(page(477620330,169),'28th General Hospital, June 16')+'; '+link(page(566969396,2181),'return to duty')+'; '+link(page(483356036,183),'Combat Infantryman Badge order')+'; '+link(page(460758388,704),'arrival at Fort Dix, January 15, 1944')+'. Matched by serial number. '+J,page(478565294,441)),
    (51,'96th Infantry Division — wartime itinerary','Departure from the Philippines on March 27, 1945, and the move to Mindoro after Okinawa.','https://www.lonesentry.com/usdivisions/history/infantry/division/pacific/96th_infantry_division.html')]
    rep('</ol>',''.join(src(*x) for x in new)+'</ol>')
    rep('His individual movements and the circumstances of the wound remain unverified; this page','The nature of his wound, his hospital and his ship remain unknown. This page')
    return h
