from pathlib import Path
from PIL import ImageFont
from long_template_v2 import *
F=Path(__import__('os').environ['HANZI_CJK_FONT'])
assert next_long_release('2026-11-27').isoformat()=='2026-11-28'
assert not long_release_day('2026-11-27') and long_release_day('2026-12-01')
authorize_export('2026-11-27','2026-11-28',CHANNEL_ID)
try:authorize_export('2026-11-27','2026-11-28','UCz1xZMze4b1zv-zwGE6dh8w')
except ValueError:pass
else:raise AssertionError('Wrong channel passed')
assert latin_text('It’s okay')=="It's okay"
f=ImageFont.truetype(str(caption_font_path(F,"It's okay")),36)
assert f.getlength("'")<f.getlength('s') and 'DejaVu' in str(caption_font_path(F,"It's okay"))
from PIL import Image
for lines in [["It's okay."],['Qǐng děng yíxià.','Please wait a moment.']]:
 im,ev=draw_captions(Image.new('RGB',(1280,720)),lines,F)
 assert ev['box'][3]<=.92*720 and ev['box'][1]>=.75*720
im,ev=draw_captions(Image.new('RGB',(1280,720)),['Let me help you.'],F,[(0,550,1280,720)])
assert ev['fallback']
print('PASS anchored date, exact channel, Latin apostrophe, two-line lower third, protected-region fallback')
text='Quick recap: ask whether stopping is possible, give the location, then wait for the vehicle to stop before getting out.'
pages=caption_pages(text,0,7.616,f,1075.2)
assert len(pages)==2 and pages[-1]['lines'][-1]=='out.'
assert len(pages[-1]['lines'])==2 and all(p['end']-p['start']>=.65 for p in pages)
assert ' '.join(line for p in pages for line in p['lines'])==text
print('PASS three-line recap retains final word with context and reading time')
from PIL import ImageDraw
native=Image.new('RGB',(1280,720),'navy')
ImageDraw.Draw(native).rectangle((0,680,1279,719),fill='yellow')
scene=dict(start=0,end=2,scene='test',index=0,cues=[],native_landscape=True)
result,_=compose(scene,1,lambda *_:native.copy(),{},F,F.parent)
assert result.tobytes()==native.tobytes(), 'Native full-bleed canvas must not be stretched/cropped'
print('PASS native landscape preserves actual canvas and bottom scene content')
