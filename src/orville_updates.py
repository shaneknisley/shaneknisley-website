"""Research additions to Orville's memorial. build.py's memorial() applies EDITS to Shane's original page."""
def s(n): return f'<a class="source" href="#s{n}" aria-label="Source {n}">[{n}]</a>'
def ev(date,iso,title,text,unit=''): return f'<div class="event{unit}"><time datetime="{iso}">{date}</time><span class="node"></span><div class="event-content"><h3>{title}</h3><p>{text}</p></div></div>\n'
AAR='https://drive.google.com/file/d/14-Kh5fLm3gdRI8TbX8R9mo7FJsjJD_d1/view'
DIV='https://eucmh.com/2025/03/20/okinawa-or-report-june-1945-96th-infantry-division/3/'
def src(n,t,p,u=None):
    t=f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' if u else t
    return f'<li id="s{n}"><span class="number">{n}</span><div><strong>{t}</strong><p>{p}</p></div></li>\n'
TELEGRAM=f'''<figure class="clipping-figure telegram"><img src="assets/orville/telegram.webp" width="1136" height="833" loading="lazy" alt="Western Union telegram dated July 26, 1945, telling Mrs. Edna M. Knisley of Greenfield, Ohio, that her husband was slightly wounded on Okinawa on June 22, 1945">
<figcaption><strong>The telegram to Edna, July 26, 1945.</strong> “The Secretary of War desires me to express his deep regret that your husband PFC Knisley Orrivelle F was slightly wounded on Okinawa 22 June 45. Continue to address mail to him as formerly or until new address is received from him.” Signed Witsell, Acting The Adjutant General. His first name is spelled as typed. Family-held; the house number is covered here for privacy. {s(15)}</figcaption></figure>
'''
def card(d,h,p): return f'<article class="battle-card"><time>{d}</time><h3>{h}</h3><p>{p} {s(16)}</p></article>\n'
COMPANY=f'''<h3 class="subheading" id="company">Company M and the 3rd Battalion</h3>
<p>Orville’s company was the heavy weapons company of the 3rd Battalion, 382nd Infantry. It supported the battalion’s three rifle companies, I, K and L, with .30-caliber machine guns and 81 mm mortars.{s(18)} Capt. W. G. Procknow is the only commander the regiment’s Okinawa report lists for Company M. The report follows battalions more closely than single companies, so the account below is the battalion’s story.{s(16)}</p>
<p class="company-note"><strong>What this does and does not show:</strong> the date Orville joined Company M is not known, so the earlier actions may have come before his time with it.</p>
<div class="battle-grid">
'''+card('1–10 April 1945','From the beaches to the first ridges','The battalion landed on April 1 and spent the first days in reserve. It went into action on April 8, taking a small ridge on the regiment’s left. On April 10 its supporting tanks bogged down and it gained 200 yards.')\
+card('20–21 April 1945','Tombstone Ridge and the escarpment','The battalion finished taking Tombstone Ridge on April 20. The next morning it climbed the escarpment beyond under machine gun, mortar and artillery fire, then drove off three counterattacks that afternoon.')\
+card('22 April – 9 May 1945','Rest and rebuilding','Heavy losses had cut the regiment’s combat efficiency to 57 percent, and it was pulled back to rest. It received 1,100 replacements on May 1 and trained them for about a week before returning to the front.')\
+card('10–19 May 1945','Item, Baker and Dick Hills','The battalion took Item Hill across an open field and captured Baker Hill on May 12. It then fought up the steep slopes of Dick Hill, trading grenades with defenders just over the crest. The regiment called May 10–31 its most difficult fighting.')\
+card('Late May 1945','Rain and mud','By May 22 the roads to the front were impassable to wheeled vehicles. Supplies had to be hand-carried at least 400 yards up steep slopes. A heavy weapons company needed a steady supply of ammunition.')\
+card('16–21 June 1945','The last line at Aragachi','The battalion returned to the line at Ozato on June 16 and fought south through caves and pillboxes. After Aragachi fell, it dug in just south of the village. The regiment then began clearing out positions it had bypassed.')+f'''</div>
<p class="company-note"><strong>The regiment’s losses on Okinawa:</strong> 380 killed in action, 104 who died of wounds, and 1,904 wounded in action.{s(16)}</p>
'''
EDITS=[
('<div class="callout"><p class="tag wound">',COMPANY+'<div class="callout"><p class="tag wound">'),
('<a href="#okinawa">Okinawa</a>','<a href="#okinawa">Okinawa</a><a href="#company">His company</a>'),
('.callout{margin-top:25px;','.company-note{margin:14px 0 22px;max-width:950px;font-size:.93rem}#company{scroll-margin-top:90px}#company+p{margin-top:12px;max-width:950px}\n.telegram{max-width:860px;margin-inline:auto}.telegram img{display:block;width:100%;height:auto}\n.callout{margin-top:25px;'),
# his job and company
('by carrying and supplying ammunition. His qualifications','by carrying and supplying ammunition. Company M was its battalion’s heavy weapons company, armed with .30-caliber machine guns and 81 mm mortars, so he most likely supplied one of those crews.'+s(18)+' His qualifications'),
('The exact date he joined that company has not yet been established.','Capt. W. G. Procknow is the only commander the regiment’s Okinawa report lists for Company M.'+s(16)+' The exact date Orville joined the company has not yet been established.'),
('Personal identifiers and unrelated private details are intentionally omitted.','Some details unrelated to his service are omitted from this summary.'),
# clipping date
('Family-held newspaper clipping, date and publication not yet established.','Family-held newspaper clipping, most likely from January to March 1944. The publication is not yet established.'),
('apparently before his documented service overseas. ','before his documented service overseas. Edwin’s address, APO 90 at Fort Dix, New Jersey, suggests the clipping’s date: APO 90 served the 90th Infantry Division, which had fully arrived at Fort Dix by January 8, 1944, and sailed from New York on March 23. '+s(19)),
('<time>Wartime (undated)</time>','<time datetime="1944">Early 1944</time>'),
('The publication date and length of his assignment are not established. ','The clipping most likely dates from January to March 1944. Camp Croft was an infantry training center; the length of his assignment is not established. '+s(19)),
# timeline
('<div class="event wounded">',
 ev('1 May 1945','1945-05-01','1,100 replacements join the 382nd Infantry',f'The regiment rested and rebuilt before returning to the line. Orville may have joined then, or earlier on Leyte. {s(16)}',' unit')
 +ev('19–21 Jun 1945','1945-06-19','His battalion fights through Aragachi',f'The 3rd Battalion attacked toward the village of Aragachi. After the regiment took it, the battalion set up a defensive perimeter just to the south on June 21. {s(16)}{s(17)}',' unit')
 +'<div class="event wounded">'),
('It also records his Purple Heart. ','It also records his Purple Heart. The Army’s telegram to his wife described him as “slightly wounded.” '+s(15)),
('<div class="event unit"><time datetime="1945-09-02">',ev('26 Jul 1945','1945-07-26','The Army notifies his wife, Edna',f'The War Department wired his wife in Greenfield, 34 days after he was wounded. {s(15)}')+'<div class="event unit"><time datetime="1945-09-02">'),
# the day he was wounded
('He was 29 years old. Although','He was 29 years old. A War Department telegram to his wife gives the same date and place, and describes him as “slightly wounded.”'+s(15)+' Although'),
('<p>The surviving document does not identify the specific ridge, circumstances, nature of the wound, or hospital.',f'<p><strong>Where his battalion was.</strong> On June 21, the 3rd Battalion set up a defensive perimeter just south of Aragachi. The regiment was clearing out Japanese positions it had bypassed, and Okinawa was declared secure on June 22, the day he was wounded. This is his battalion’s history, not proof of his exact position.{s(16)}{s(17)}</p><p>The surviving documents do not identify the specific place, circumstances, nature of the wound, or hospital.'),
('<div class="civilians">',TELEGRAM+'<div class="civilians">'),
# Philippines
('The ribbon alone does not prove where or when he served in the Philippines. ','Combat there was not required for the ribbon: 30 days of service in the islands could qualify. The ribbon alone does not prove where or when he served in the Philippines. '+s(20)),
# next steps
('<article class="research-item"><h3>Family history &amp; photographs</h3>','<article class="research-item"><h3>Wartime hospital card</h3><p>Army hospital admission cards from 1942 to 1954 survive for many soldiers, often listed by serial number without a name. A card for Orville could describe his wound and treatment.</p><a href="https://www.fold3.com/publication/1088/us-wwii-hospital-admission-card-files-1942-1954" target="_blank" rel="noopener">Search the hospital cards ↗</a></article>\n<article class="research-item"><h3>Greenfield Daily Times</h3><p>The Highland County District Library offers this newspaper in digital form. Early 1944 issues may hold the brothers’ clipping, and issues from late July and August 1945 may carry a notice that Orville was wounded.</p><a href="https://www.timesgazette.com/1970/01/01/library-digitizing/" target="_blank" rel="noopener">About the digitized newspapers ↗</a></article>\n<article class="research-item"><h3>Family history &amp; photographs</h3>'),
('The family portrait and newspaper clipping now help','The family portrait, newspaper clipping and telegram now help'),
# sources
('based on the family’s military document and wartime newspaper clipping.','based on the family’s military document, wartime newspaper clipping and War Department telegram.'),
('<p>Undated clipping featuring','<p>Clipping featuring'),
('Publication name and date not yet established.</p></div></li>\n','Most likely January to March 1944; publication name not yet established.</p></div></li>\n'
 +src(15,'Family-held Western Union telegram to Mrs. Edna M. Knisley','War Department notice sent from Washington, July 26, 1945. Reports PFC Knisley “slightly wounded” on Okinawa on June 22, 1945. Reproduced with the house number covered.')
 +src(16,'382nd Infantry — Action Against Enemy Report, April 1–June 30, 1945','The regiment’s own report on Okinawa, including company commanders, replacements and the fighting around Aragachi. Scan shared by the 96th Infantry Division Association Heritage Fund. The pages consulted do not name Orville.',AAR)
 +src(17,'96th Infantry Division operations report, June 1945','Day-by-day positions of the 3rd Battalion, 382nd Infantry. Transcribed by the European Center of Military History.',DIV)
 +src(18,'U.S. Army infantry battalion organization, 1944','Weapons and crews of the heavy weapons company. In <a href="https://drive.google.com/file/d/196ypBWKlPKmTEmW5mALFUm12nGgwYiqJ/view" target="_blank" rel="noopener">an officer’s account</a>, Company H, the 2nd Battalion’s counterpart to Company M, is also called a heavy weapons company.','https://miniatures.de/toe-1944-us-army-infantry-battalion.html')
 +src(19,'90th Infantry Division at Fort Dix, 1944','Arrival by January 8, 1944, and <a href="https://backtonormandy.org/the-history/divisions-infantry/90-infantry-division-usa/104779-90-infantry-division-usa-to-europe.html" target="_blank" rel="noopener">departure from New York</a> on March 23. Used to estimate the clipping’s date. See also <a href="https://schistory.net/campcroft/training.html" target="_blank" rel="noopener">training at Camp Croft</a>.','https://backtonormandy.org/the-history/divisions-infantry/90-infantry-division-usa/104777-90-infantry-division-usa-training-and-building.html')
 +src(20,'Philippine Liberation Medal','Eligibility rules, including the 30-day service provision.','https://en.wikipedia.org/wiki/Philippine_Liberation_Medal')),
('Detailed company-level service and the circumstances','His individual movements and the circumstances'),
]
def apply(h):
    for a,b in EDITS:
        assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b)
    return h
