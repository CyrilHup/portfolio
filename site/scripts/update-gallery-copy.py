from pathlib import Path
import re

path=Path(__file__).resolve().parents[1]/'dist/index.html'
text=path.read_text(encoding='utf-8')
text=text.replace('The lead figure shows the architecture from my manuscript; the linked timeline comes from an existing failure-comparison campaign.', 'The carousel explains the implementation and shows a clearer rendering of events from an existing failure-comparison campaign. The diagram depicts snapshots enabled; the recorded B3/P1_off comparison disables snapshots and restarts affected states from the source model.')
text=text.replace('The screenshot shows the public landing page, whose examples illustrate the product.', 'The carousel shows the public diagnostic simulator before and after an answer, plus the landing page. The simulator uses preset questions and explanations rather than a live tutor response.')
text=text.replace('The carousel shows the weekly calendar, plan and list view in an anonymous local preview with default values.', 'The carousel shows statistics and Garmin telemetry from my connected application. Recorded activities and derived training indicators are distinct. Reading the history does not test workout writes, moves or swaps.')
first={
    'tta':('tta-overview.svg','Implementation overview','Two input streams have separate model state. Snapshot writers commit recovery capsules; the surviving controller restores state after a worker fails.'),
    'expression':('expression-smirk-hands-demo.png','AI-generated person · Actual face and hand recognition','Selected smirk and peace-sign example. Actual app prediction: Smug + Peace. The display uses app drawing functions with repositioned overlays; this is an illustration, not an accuracy benchmark.'),
    'pedagogy':('twiny-question.png','Inside Twiny: the diagnostic simulator','An interactive preset Python diagnostic question from the public website, with no student account or tutor-model call.'),
    'sport':('sport-stats.jpg','From activity history to training statistics','Actual statistics from my connected application. Recorded activities and estimated training indicators are distinct.'),
    'routes':('routes-optimized.png','Import stops → calculate a route','Actual sample route calculation: 116.4 km, 1 h 59 min estimated by OSRM. Default car profile. Map data © OpenStreetMap contributors.')
}
for project,(file,title,caption) in first.items():
    pattern=rf'(<article[^>]*id="{project}"[\s\S]*?)(<figure>[\s\S]*?</figure>)'
    figure=f'<figure><button class="image-button" data-enlarge aria-label="Enlarge {title}"><img src="assets/{file}" alt="{title}. {caption}" loading="lazy"></button><figcaption>{title} · {caption}</figcaption></figure>'
    text,count=re.subn(pattern,lambda m:m.group(1)+figure,text,count=1)
    assert count==1,project
path.write_text(text,encoding='utf-8')
