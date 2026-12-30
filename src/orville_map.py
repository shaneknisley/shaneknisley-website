"""The campaign map: a closed panel in the Okinawa section that opens to nine stops.

Started from a map Shane made with Perplexity (its coastline is OpenStreetMap data). The markers are placed again from
the grid references in the 382nd Infantry's own journals, because that map had Aragachi about 3 km too far east."""
import json
from pathlib import Path
COAST=(Path(__file__).parent/'orville'/'okinawa-coast.txt').read_text()

def xy(lon,lat): return round((lon-127.65)*1301.5+112.9,1),round((26.3-lat)*1450.5+97.1,1)
def grid(e,n):
    """1945 Army grid (1,000-yard squares) to map position, tied to Hill 167 / Yuza-Dake at 7761-V."""
    return xy(127.7058+(e-77.3)*.009155,26.1263+(n-61.1)*.008255)

BEFORE,THERE='Before Orville arrived','During his time in Company M'
# number, place, position, label side, dates, his place in it, text, sources
STOPS=[
 (1,'The landing',xy(127.7442,26.3285),'l','April 1, 1945',BEFORE,'The 96th Division comes ashore near Sunabe. Orville is still in the replacement system.',(2,25)),
 (2,'Kakazu Ridge',xy(127.737,26.259),'l','April 1945',BEFORE,'The easy advance ends. Kakazu Ridge guards the way to the main Japanese defenses at Shuri.',(2,4)),
 (3,'Tombstone Ridge',grid(83.0,76.9),'r','April 20–21, 1945',BEFORE,'His future battalion finishes taking Tombstone Ridge, then climbs the escarpment beyond. Heavy losses send the regiment back to rest, and replacements arrive. Orville is most likely one of them.',(16,40)),
 (4,'Dick Hill',grid(81.0,72.6),'r','May 10–31, 1945',THERE,'The battalion takes Item and Baker Hills, then fights up Dick Hill. The regiment called these weeks its most difficult fighting.',(16,)),
 (5,'Conical Hill',xy(127.75,26.21),'r','May 1945',THERE,'A neighboring regiment, the 383rd, captures Conical Hill, at the eastern end of the Shuri defenses.',(2,4)),
 (6,'Yuza-Dake and Yaeju-Dake',xy(127.7135,26.1300),'t','June 10–17, 1945',THERE,'The division breaks the last organized Japanese defenses in its area.',(2,3)),
 (7,'Ozato',grid(76.3,61.0),'l','June 16, 1945',THERE,'His battalion returns to the line here and fights south through caves and pillboxes.',(16,)),
 (8,'Aragachi',grid(76.1,60.0),'r','June 20–21, 1945',THERE,'The regiment takes the village. The 3rd Battalion sets up a defensive perimeter just to the south.',(16,17)),
 (9,'Where he was wounded',grid(76.2,60.5),'z','June 22, 1945',THERE,'Company M stops an enemy night infiltration, and Orville is lightly wounded. The report says “vicinity Ozato.” The shaded area shows the ground his battalion held around Ozato and Aragachi. The exact spot is not known.',(21,40)),
]

CSS='''
.mapbox{margin:34px 0;border:1px solid #c8bdab;background:#f9f5ea}.mapbox>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:16px;padding:18px 22px;font-weight:650}.mapbox>summary::-webkit-details-marker{display:none}.mapbox>summary small{display:block;font-weight:400;color:#5a6258;margin-top:2px;font-size:.88rem}.mapbox>summary::after{content:"Open map";margin-left:auto;white-space:nowrap;border:1px solid #9c713b;color:#75511f;padding:7px 14px;font-size:.84rem}.mapbox[open]>summary::after{content:"Close map"}
.mapbox>summary:focus-visible,.map-nav button:focus-visible,.map-pin:focus-visible{outline:3px solid #9c713b;outline-offset:2px}
.map-body{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:26px;padding:4px 22px 22px;align-items:start}.map-body svg{display:block;width:100%;height:auto;max-height:620px;background:#dde6e3;border:1px solid #c8bdab}
.map-pin{cursor:pointer}.map-pin circle.dot{fill:#fffdf7;stroke:#75511f;stroke-width:1.2}.map-pin .n{font:600 9.5px Inter,Arial,sans-serif;fill:#75511f;text-anchor:middle}.map-pin.on circle.dot{fill:#8c3a2b;stroke:#8c3a2b}.map-pin.on .n{fill:#fff}.map-lbl{font:600 9.5px Inter,Arial,sans-serif;fill:#222a24;paint-order:stroke;stroke:#f7f4e9;stroke-width:3;stroke-linejoin:round}.map-place{font-weight:400;fill:#5a6258}
.map-zone{pointer-events:none}.map-far .near,.map-near .far{display:none}.map-zone{fill:#8c3a2b;fill-opacity:.2;stroke:#8c3a2b;stroke-width:.35;stroke-dasharray:1.2 .8}
.map-card{min-height:230px}.map-card h3{margin:4px 0 6px;font-size:1.55rem}.map-card .when{font-weight:650;color:#75511f;margin:0}.map-card .phase{display:inline-block;margin:0 0 12px;padding:3px 10px;font-size:.8rem;background:#e7e2d3;color:#3f463f}.map-card .phase.there{background:#dfe7dc;color:#24452f}.map-nav{display:flex;gap:10px;margin-top:16px;align-items:center}.map-nav button{font:inherit;font-size:.9rem;padding:10px 16px;border:1px solid #9c713b;background:#fffdf7;color:#75511f;cursor:pointer}.map-nav button:disabled{opacity:.4;cursor:default}.map-nav span{font-size:.86rem;color:#5a6258}.map-note{font-size:.82rem;color:#5a6258;margin:18px 0 0}
@media(max-width:820px){.map-body{grid-template-columns:1fr;padding:0 14px 18px}.mapbox>summary{flex-wrap:wrap;padding:16px 14px}.mapbox>summary::after{margin-left:0}.map-card{min-height:0}}
'''

JS='''<script>(function(){var box=document.getElementById('campaign-map');if(!box)return;var S=JSON.parse(document.getElementById('map-stops').textContent),svg=box.querySelector('svg'),pins=[].slice.call(svg.querySelectorAll('[data-stop]')),scaled=[].slice.call(svg.querySelectorAll('[data-xy]')),FAR=[0,0,460,480],NEAR=[128,310,115,120],cur=0;
function view(v,near){svg.setAttribute('viewBox',v.join(' '));svg.setAttribute('class',near?'map-near':'map-far');var k=v[2]/460*Math.max(1,Math.min(1.35,460/(svg.clientWidth||460)));scaled.forEach(function(g){g.setAttribute('transform','translate('+g.getAttribute('data-xy')+') scale('+k+')')})}
function show(i){cur=i;var s=S[i];box.querySelector('.when').textContent=s.when;box.querySelector('.map-card h3').textContent=s.name;var p=box.querySelector('.phase');p.textContent=s.phase;p.classList.toggle('there',s.there);box.querySelector('.map-text').innerHTML=s.text;box.querySelector('.map-count').textContent=(i+1)+' of '+S.length;var b=box.querySelectorAll('.map-nav button');b[0].disabled=i===0;b[1].disabled=i===S.length-1;pins.forEach(function(g){g.classList.toggle('on',+g.getAttribute('data-stop')===i&&!g.classList.contains('far'))});view(i>=5?NEAR:FAR,i>=5)}
pins.forEach(function(g){function go(){show(+g.getAttribute('data-stop'))}g.addEventListener('click',go);g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});
var b=box.querySelectorAll('.map-nav button');b[0].addEventListener('click',function(){if(cur)show(cur-1)});b[1].addEventListener('click',function(){if(cur<S.length-1)show(cur+1)});show(0);box.addEventListener('toggle',function(){show(cur)})})();</script>'''

def section(cite):
    pins=''
    for n,name,(x,y),side,*_ in STOPS:
        near=' near' if n>5 else ''
        lab={'l':(-13,3,'end'),'r':(13,3,'start'),'t':(0,-14,'middle'),'z':(0,0,'middle')}[side]
        if side=='z': pins+=f'<circle class="map-zone near" cx="{x}" cy="{y}" r="13"/>'
        cls='map-pin near' if n>5 else 'map-pin'
        dx,dy=(66,0) if side=='z' else (0,0)
        text='' if side=='z' else f'<text class="map-lbl" x="{lab[0]}" y="{lab[1]}" text-anchor="{lab[2]}">{name}</text>'
        if side=='z': text='<text class="map-lbl" x="79" y="3">He was wounded in this area</text>'
        pins+=f'<g class="{cls}" data-stop="{n-1}" data-xy="{x},{y}" transform="translate({x},{y})" tabindex="0" role="button" aria-label="Stop {n}: {name}"><circle cx="{dx}" r="17" fill="transparent"/><circle class="dot" cx="{dx}" r="9"/><text class="n" x="{dx}" y="3.4">{n}</text>{text}</g>'
    x,y=grid(76.8,60.7)
    pins+=f'<g class="map-pin far" data-stop="5" data-xy="{x},{y}" transform="translate({x},{y})" tabindex="0" role="button" aria-label="Stops 6 to 9: June 1945"><circle r="24" fill="transparent"/><rect x="-17" y="-10" width="34" height="20" rx="10" fill="#fffdf7" stroke="#75511f" stroke-width="1.2"/><text class="n" y="3.4">6–9</text><text class="map-lbl" x="23" y="3">June 1945</text></g>'
    def place(x,y,t,a='middle'): return f'<g class="far" data-xy="{x},{y}" transform="translate({x},{y})"><text class="map-lbl map-place" text-anchor="{a}">{t}</text></g>'
    sx,sy=xy(127.7195,26.217)
    places=place(sx-4,sy+5,'Shuri','end')+place(148,247,'Naha')+place(60,330,'East China Sea')+place(345,440,'Pacific Ocean')
    stops=json.dumps([dict(name=s[1],when=s[4],phase=s[5],there=s[5]==THERE,text=s[6]+cite(*s[7])) for s in STOPS],ensure_ascii=False).replace('</','<\\/')
    f=STOPS[0]
    return f'''<details class="mapbox" id="campaign-map"><summary><span>Follow the campaign on a map<small>Nine stops, from the April landing to the place Orville was wounded</small></span></summary>
<div class="map-body"><svg class="map-far" viewBox="0 0 460 480" role="group" aria-label="Map of southern Okinawa with nine numbered stops"><path d="{COAST}" fill="#efe9d7" stroke="#a99b78" stroke-width=".7" vector-effect="non-scaling-stroke"/>{places}{pins}</svg>
<div><div class="map-card" aria-live="polite"><p class="when">{f[4]}</p><h3>{f[1]}</h3><p class="phase">{f[5]}</p><p class="map-text">{f[6]}{cite(*f[7])}</p></div>
<div class="map-nav"><button type="button">← Back</button><button type="button">Next →</button><span class="map-count">1 of 9</span></div>
<p class="map-note">Villages and hills are placed from grid references in the regiment’s journals and published coordinates, so they are approximate.{cite(39,40)} The map shows his division, regiment and battalion, not Orville’s own movements. Coastline © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>, simplified.</p></div></div>
<script type="application/json" id="map-stops">{stops}</script></details>'''
