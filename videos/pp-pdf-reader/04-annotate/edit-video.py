"""Pause, explain in the center, fade the explanation, then demonstrate. Media only."""
from pathlib import Path
import json,subprocess
import imageio_ffmpeg
root=Path(__file__).resolve().parent;out=root/'edited';out.mkdir(exist_ok=True)
r=Path('/private/tmp/pp-annotate-edit');r.mkdir(exist_ok=True)
f=imageio_ffmpeg.get_ffmpeg_exe();src=r/'normalized.mp4'
original=root/'originals/04-annotate.MP4'
if not src.exists():
 subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(original),'-vf','scale=900:1370,setsar=1,fps=30','-an','-c:v','libx264','-crf','17','-preset','fast',str(src)],check=True)
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
# Every explanation holds the first frame of the action that follows it.
steps=[
 ('intro',45.0,45.0,2.8,'ANNOTATE YOUR PDF','Write, select, and erase naturally','Keep your ideas and notes on the page.'),
 ('write',.4,5.2,2.8,'01 / WRITE ON THE PAGE','Start writing with your pen','Add handwritten notes directly to the PDF.'),
 ('highlight',7.1,10.2,3.1,'02 / HIGHLIGHT A PASSAGE','Long-press to select text','Choose a highlight color from the context menu.'),
 ('lasso',18.6,23.2,3.7,'03 / AUTO-LASSO','Circle ink to select it','With Auto-lasso enabled, draw a closed loop.\nThen drag the selected ink to move it.'),
 ('erase',24.0,25.65,3.5,'04 / SCRATCH OUT TO ERASE','Scratch out unwanted ink','Scribble back and forth over the stroke.\nThe crossed-out ink disappears.'),
 ('note',28.0,33.4,3.2,'05 / ADD A NOTE','Add a note to a highlight','Open the context menu,\nthen tap the note icon.'),
 ('save-note',34.7,39.3,3.0,'05 / SAVE YOUR NOTE','Write your note, then save it','Tap the checkmark when you are finished.'),
 ('indicator',40.2,43.4,3.7,'06 / SPOT AN ATTACHED NOTE','The small square means there is a note','A square beside the highlight indicates\nthat an attached note is available.'),
 ('shapes',48.7,58.4,3.4,'07 / DRAW AND ADJUST','Add shapes and arrows','Sketch your annotations,\nthen use selection handles to adjust them.'),
 ('ending',58.6,58.6,3.0,'KEEP YOUR IDEAS ON THE PAGE','Annotate without breaking your flow','Write. Highlight. Auto-lasso. Scratch out to erase.'),
]
# Give longer explanations extra reading time before the unchanged fade.
steps=[(name,a,b,max(5.8,pause+(3.2 if '\n' in sub or len(title+' '+sub)>95 else 2.7)),k,title,sub) for name,a,b,pause,k,title,sub in steps]
def label(s,size,x,y,b=False,color='0x1c2029'):
 p=r/f'text-{label.count}.txt';label.count+=1;p.write_text(s)
 return f"drawtext=fontfile='{bold if b else font}':textfile='{p}':fontsize={size}:fontcolor={color}:x='{x}':y='{y}'"
label.count=0
stage=["pad=1080:1800:90:158:color=0xf4f5f7",'drawbox=x=89:y=157:w=902:h=1372:color=0xd6dae0:t=1',label('P&P PDF READER',23,90,40,True,'0xa90f20'),label('Write, highlight, and erase',43,90,78,True),label('Recorded on iPad  •  Touch cues added for clarity',19,90,1750,color='0x737b89')]
# The former lower legend area is deliberately empty while actions play.
enc=['-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-r','30']
def run(args):
 with (r/'render.log').open('a') as log:subprocess.run([f,'-hide_banner','-loglevel','error','-y']+args,check=True,stdout=log,stderr=log)
def cue(filters,t,x,y,hold=False):
 e=f'between(t,{t:.4f},{t+(.55 if hold else .35):.4f})'
 for glyph,size,col in [('●',40,'white@0.85'),('○',72,'0xc51b2b')]:
  filters.append(label(glyph,size,f'90+900*{x}-text_w/2',f'158+1370*{y}-text_h/2',color=col)+f":enable='{e}'")
def swipe(filters,t,d,count,direction):
 e=f'between(t,{t},{t+d})';pr=f'clip((t-{t})/{d},0,1)'
 for i in range(count):
  x=f'90+900*{.5+(i-(count-1)/2)*.11}-text_w/2' if direction=='down' else f'90+900*(.28+.40*{pr})-text_w/2'
  y=f'158+1370*(.22+.28*{pr})-text_h/2' if direction=='down' else f'158+1370*{.50+i*.08}-text_h/2'
  for glyph,size,col in [('●',40,'white@0.85'),('○',72,'0xc51b2b')]:filters.append(label(glyph,size,x,y,color=col)+f":enable='{e}'")
segments=[];notes=[];captions=[];off=0
for i,(name,a,b,pause,kicker,title,sub) in enumerate(steps):
 still=r/f'{name}.png';run(['-ss',str(a),'-i',str(src),'-frames:v','1',str(still)])
 graphic=['drawbox=x=90:y=158:w=900:h=1370:color=black@0.44:t=fill','drawbox=x=95:y=670:w=890:h=355:color=0xfdfdfd:t=fill','drawbox=x=95:y=670:w=6:h=355:color=0xc51b2b:t=fill',label(kicker,23,'(w-text_w)/2',712,True,'0xa90f20'),label(title,40 if len(title)<33 else 36,'(w-text_w)/2',774,True)]
 lines=sub.splitlines()
 for j,line in enumerate(lines):graphic.append(label(line,28,'(w-text_w)/2',853+j*43,color='0x5a6373'))
 # Fade the entire explanation layer away, revealing the same paused frame beneath it.
 # Action and touch cues start only after this clip has ended.
 fc='[0:v]'+','.join(stage)+',split[clean][cardbase];[cardbase]'+','.join(graphic)+f',format=yuva420p,fade=t=out:st={pause-.5}:d=0.45:alpha=1[card];[clean][card]overlay=format=auto:shortest=1[out]'
 card=r/f'{i:02}-card.mp4';run(['-loop','1','-framerate','30','-i',str(still),'-filter_complex',fc,'-map','[out]','-frames:v',str(round(pause*30))]+enc+[str(card)])
 segments.append(card);captions.append((off,off+pause,title+'. '+sub.replace('\n',' ')))
 notes.append({'step':name,'announcement_start':off,'pause':pause,'source_start':a,'source_end':b,'action_start':off+pause});off+=pause
 if b>a:
  vf=['setpts=PTS-STARTPTS']+stage
  # Ink, lasso, and scratch-out motions are already visible in the recording.
  # Add only the brief menu-button cues; do not obscure the handwritten strokes.
  if name=='highlight':cue(vf,2.35,.052,.282)
  if name=='note':cue(vf,4.55,.282,.343)
  if name=='save-note':cue(vf,3.9,.789,.343)
  act=r/f'{i:02}-action.mp4';run(['-ss',str(a),'-i',str(src),'-vf',','.join(vf),'-frames:v',str(round((b-a)*30))]+enc+[str(act)])
  segments.append(act);off+=round((b-a)*30)/30
 print('Rendered',name,flush=True)
(r/'concat.txt').write_text('\n'.join(f"file '{p}'" for p in segments))
video=out/'04-annotate-centered-legends-readable.mp4'
run(['-f','concat','-safe','0','-i',str(r/'concat.txt'),'-c','copy','-movflags','+faststart',str(video)])
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'04-annotate-centered-legends-readable.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{s}' for a,b,s in captions)+'\n')
(root/'centered-legends-edit-notes.json').write_text(json.dumps({'duration':off,'steps':notes,'method':'Freeze, centered explanation, fade out, resume with gesture cues. No legends during actions.'},indent=2))
run(['-ss','1','-i',str(video),'-frames:v','1',str(out/'04-annotate-centered-legends-readable-poster.png')])
run(['-i',str(video),'-vf','fps=1/3.5,scale=270:-1,tile=4x4','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')])
run(['-i',str(video),'-f','null','-'])
print('COMPLETE',round(off,2),video)
