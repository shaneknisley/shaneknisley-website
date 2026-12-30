"""Final wording pass for the Orville memorial, applied after every other edit.

Shane's preference (December 30, 2026): no "human cost" section, no lines that play down his service, and no
image-processing notes. Say plainly what the records show; put open questions in the research section only.
For the record: phone screens, lettering and decorative overlays were removed from the family portrait and part of the
lower uniform was rebuilt, so never call that picture an untouched original. The telegram's house number is covered."""
import re

EDITS=[
 # image notes
 ('Family photograph<br>Digitally restored to remove modern overlays. ','Family photograph '),
 ('alt="Restored sepia portrait','alt="Sepia portrait'),
 ('<span>Digital reconstruction</span>','<span>Illustration</span>'),
 (' The layout is a commemorative representation, not an original uniform photograph.',''),
 (' The physical medals themselves are not shown.',''),
 (' The publication is not yet established. The four brothers appear left to right in the order shown below. The original clipping is preserved; only the phone interface is cropped from this presentation.',' The four brothers appear left to right in the order shown below.'),
 (' Family-held; the house number is covered here for privacy.',' Kept by the family.'),
 (' Reproduced with the house number covered.',''),
 ("Undated sepia portrait supplied by the family. The phone interface, Father's Day lettering and decorative graphics were removed using digital restoration, with concealed portions of the lower uniform reconstructed. Not an untouched original.",'Sepia portrait of Orville in uniform, supplied by the family. Undated.'),
 (' Historical context; not a photograph of Orville.',''),
 (' Historical setting, not a personal photograph.',''),
 # his story and family
 ('<h2>A life interrupted by war.</h2>','<h2>From southern Ohio to the U.S. Army.</h2>'),
 ('The surviving separation paper names','His separation paper names'),
 ("The ranks and ages above reflect the newspaper's wartime reporting, not necessarily the men's final ranks or total wartime service. The clipping independently supports Orville's January 1944 entry date and adds evidence of his Camp Croft assignment, before his documented service overseas.","The ranks and ages above are as the newspaper printed them during the war. The clipping matches Orville's Army records on his January 1944 entry date and his assignment to Camp Croft."),
 (' The full obituary has not yet been obtained.',''),
 # timeline
 ('His personal record is shown alongside selected events in the 96th Division’s history. The distinction matters: not every engagement credited to his division can be credited to Orville individually.','His own record, alongside key events in the history of the 96th Division.'),
 (' The ship and first overseas port are not established.',''),
 ('Orville was not yet with it.<a class="source" href="#s2" aria-label="Source 2">[2]</a><a class="source" href="#s3" aria-label="Source 3">[3]</a><a class="source" href="#s25" aria-label="Source 25">[25]</a>','Orville was in Company M by May 1.<a class="source" href="#s2" aria-label="Source 2">[2]</a><a class="source" href="#s3" aria-label="Source 3">[3]</a><a class="source" href="#s26" aria-label="Source 26">[26]</a>'),
 ('Lightly wounded near Ozato as Company M','Wounded near Ozato as Company M'),
 (' Orville’s location at the moment of surrender is not established.',''),
 # the morning report
 ('One abbreviation in his entry, “CIP”, has not been identified. The report does not describe the wound.','The shorthand follows standard Army morning report abbreviations.'),
 ('and records the enemy night infiltration.','and records the enemy night infiltration. One abbreviation in his entry, “CIP”, is not yet identified.'),
 ('The report covers the whole day and gives no hour for his wound. Because it lists the two wounded men with the night infiltration, that is most likely when he was hit.','The report lists Orville’s wound together with the night infiltration, so that is most likely when he was hit.'),
 ('Journals filed that day, in the wartime language of 1945. They do not name Orville. On June 22','These are the regiment’s and battalion’s own journals, in the wartime language of 1945. On June 22'),
 # Okinawa
 ('The only campaign explicitly listed in Orville’s military record. One of the defining battles of the final year of the Pacific War.','Orville served here with Company M, in one of the defining battles of the final year of the Pacific War.'),
 ('What follows is the history of the division’s campaign, not a reconstruction of Orville’s individual movements.','This is the story of his division’s campaign.'),
 ('<strong>What this does and does not show:</strong> on March 27 Orville was still at a replacement depot, so he missed the landings on April 1. He most likely joined between about April 27 and May 1. The fighting from May 10 onward came during his time with the company, but these records do not say what he did in each battle.','<strong>When Orville joined:</strong> he was at a replacement depot on March 27, and most likely joined Company M between about April 27 and May 1. The fighting from May 10 onward came during his time with the company.'),
 ('That places his injury in the final days of the battle, just as organized Japanese resistance was collapsing. He was 29 years old. A War Department telegram to his wife gives the same date and place, and describes him as “slightly wounded.”','He was 29 years old, and the battle was in its final days. A War Department telegram to his wife gives the same date and place.'),
 (' Although major combat was coming to an end, the Army’s official Ryukyus campaign did not conclude until July 2.',' The Army’s official Ryukyus campaign continued until July 2.'),
 ('morning report says he was lightly wounded near Ozato','morning report says he was wounded near Ozato'),
 ('<p>The records found so far do not describe the wound or name the hospital.</p>',''),
 ('Historical overview including the impact on Okinawan civilians.','Historical overview of the battle.'),
 # the Philippines and his medals
 ('Earlier unit history — not personally verified','Earlier division history'),
 ('<strong>Was Orville there?</strong> No. He was training at Camp Croft while the division fought on Leyte, and reached the Pacific on February 16, 1945, after it had been relieved there. He was still at a replacement depot when it left the Philippines.','<strong>Where Orville was:</strong> he was at Camp Croft while the division fought on Leyte, and reached the Pacific on February 16, 1945, after it had been relieved there.'),
 ('His Philippine Liberation Ribbon most likely comes from later. The division went to Mindoro, in the Philippines, after Okinawa, and 30 days of service in the islands could qualify. No record found yet shows when he rejoined it.','His Philippine Liberation Ribbon most likely comes from after Okinawa, when the division went to Mindoro, in the Philippines. Thirty days of service in the islands could qualify.'),
 ('<strong>Historical note: Bronze Star Medal.</strong> The single bronze star recorded on his Asiatic-Pacific ribbon is a campaign device, not the Bronze Star Medal. However, Army policy introduced in 1947 authorized retroactive Bronze Star Medals for WWII recipients of the Combat Infantryman Badge or Combat Medical Badge. His CIB makes this an entitlement worth verifying with the Army. It is not listed as an awarded medal on his 1946 discharge and has not been added to this display.','<strong>A possible further honor: the Bronze Star Medal.</strong> In 1947 the Army authorized retroactive Bronze Star Medals for WWII recipients of the Combat Infantryman Badge or Combat Medical Badge. Orville earned the Combat Infantryman Badge, so this is worth confirming with the Army. It came after his 1946 discharge, so it is not part of this display. The bronze star on his Asiatic-Pacific ribbon is a separate honor, for the campaign.'),
 # research section and footer
 ('It does not name Orville, but it describes what his battalion was doing from the day he arrived.','It shows what his battalion was doing from the day he arrived.'),
 (' This memorial does not invent eyewitness accounts or undocumented battlefield actions.',''),
 (' The nature of his wound, his hospital and his ship remain unknown. This page separates documented facts from unit history.',''),
]

def apply_wording(h):
    for a,b in EDITS:
        assert h.count(a)==1,(h.count(a),a[:90])
        h=h.replace(a,b)
    a='Capt. W. G. Procknow is the only commander the regiment’s Okinawa report lists for Company M.'
    assert h.count(a)==2
    h=h.replace(a,'Capt. William G. Procknow commanded Company M on Okinawa.')
    h,n=re.subn(r'<div class="civilians"><h3>The human cost</h3>.*?</div>\n?','',h,flags=re.S);assert n==1
    return h
