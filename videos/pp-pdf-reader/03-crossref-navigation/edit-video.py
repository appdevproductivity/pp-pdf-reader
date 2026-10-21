"""Pause, explain in the center, fade the explanation, then demonstrate. Media only."""
from pathlib import Path
import json,subprocess
import imageio_ffmpeg
root=Path(__file__).resolve().parent;out=root/'edited';out.mkdir(exist_ok=True)
r=Path('/private/tmp/pp-crossref-edit');r.mkdir(exist_ok=True)
f=imageio_ffmpeg.get_ffmpeg_exe();src=r/'normalized.mp4'
original=root/'originals/03-crossref-navigation.MP4'
if not src.exists():
 subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(original),'-vf','scale=900:1370,setsar=1,fps=30','-an','-c:v','libx264','-crf','17','-preset','fast',str(src)],check=True)
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
# Every explanation holds the first frame of the action that follows it.
steps=[
 ('intro',2.8,2.8,2.8,'CROSS-REFERENCE NAVIGATION','Follow references without losing your place','Preview a link, open its page, then return.'),
 ('citation',.8,5.3,3.5,'01 / PREVIEW A CITATION','Tap once to open split view','The linked passage opens and blinks.\nTap the X to close the preview.'),
 ('figure',12.8,17.6,3.5,'02 / PREVIEW A FIGURE','Tap a figure cross-reference once','The linked figure opens in split view.\nIts destination blinks to guide your eye.'),
 ('full',23.0,25.1,3.2,'03 / OPEN THE FULL PAGE','Double-tap the cross-reference','Jump to the linked page in full-screen view.'),
 ('back',25.1,27.3,3.2,'04 / RETURN TO YOUR READING','Swipe right with two fingers','Return to the page you were reading before the jump.'),
 ('ending',15.0,15.0,3.2,'KEEP YOUR PLACE','One tap to preview. Two taps to jump.','Swipe right with two fingers to return.'),
]
# Give longer explanations extra reading time before the unchanged fade.
steps=[(name,a,b,max(3.8,pause+(1.6 if '\n' in sub or len(title+' '+sub)>95 else 1.0)),k,title,sub) for name,a,b,pause,k,title,sub in steps]
def label(s,size,x,y,b=False,color='0x1c2029'):
 p=r/f'text-{label.count}.txt';label.count+=1;p.write_text(s)
 return f"drawtext=fontfile='{bold if b else font}':textfile='{p}':fontsize={size}:fontcolor={color}:x='{x}':y='{y}'"
label.count=0
stage=["pad=1080:1800:90:158:color=0xf4f5f7",'drawbox=x=89:y=157:w=902:h=1372:color=0xd6dae0:t=1',label('P&P PDF READER',23,90,40,True,'0xa90f20'),label('Cross-reference navigation',43,90,78,True),label('Recorded on iPad  •  Touch cues added for clarity',19,90,1750,color='0x737b89')]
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
  if name=='citation':
   cue(vf,.65,.595,.537)
   cue(vf,3.90,.50,.32)
  if name=='figure':
   cue(vf,.45,.667,.227)
   cue(vf,3.82,.50,.32)
  if name=='full':
   cue(vf,.50,.667,.227)
   cue(vf,.73,.667,.227)
  if name=='back':swipe(vf,.05,.65,2,'right')
  act=r/f'{i:02}-action.mp4';run(['-ss',str(a),'-i',str(src),'-vf',','.join(vf),'-frames:v',str(round((b-a)*30))]+enc+[str(act)])
  segments.append(act);off+=round((b-a)*30)/30
 print('Rendered',name,flush=True)
(r/'concat.txt').write_text('\n'.join(f"file '{p}'" for p in segments))
video=out/'03-crossref-navigation-centered-legends.mp4'
run(['-f','concat','-safe','0','-i',str(r/'concat.txt'),'-c','copy','-movflags','+faststart',str(video)])
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'03-crossref-navigation-centered-legends.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{s}' for a,b,s in captions)+'\n')
(root/'centered-legends-edit-notes.json').write_text(json.dumps({'duration':off,'steps':notes,'method':'Freeze, centered explanation, fade out, resume with gesture cues. No legends during actions.'},indent=2))
run(['-ss','1','-i',str(video),'-frames:v','1',str(out/'03-crossref-navigation-centered-legends-poster.png')])
run(['-i',str(video),'-vf','fps=1/3.5,scale=270:-1,tile=4x4','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')])
run(['-i',str(video),'-f','null','-'])
print('COMPLETE',round(off,2),video)
