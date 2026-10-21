"""Pause, explain in the center, fade the explanation, then demonstrate. Media only."""
from pathlib import Path
import json,subprocess
import imageio_ffmpeg
root=Path(__file__).resolve().parent;out=root/'edited';out.mkdir(exist_ok=True)
r=Path('/private/tmp/pp-links-centered');r.mkdir(exist_ok=True)
f=imageio_ffmpeg.get_ffmpeg_exe();src=Path('/private/tmp/pp-links-edit/normalized.mp4')
original=root/'originals/02-links-and-split-view.MP4'
if not src.exists():
 subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(original),'-vf','scale=900:1370,setsar=1,fps=30','-an','-c:v','libx264','-crf','17','-preset','fast',str(src)],check=True)
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
# Every explanation holds the first frame of the action that follows it.
steps=[
 ('intro',37.8,37.8,2.8,'LINKS & SPLIT VIEW','Keep two places in view','Save targets. Link text. Read side by side.'),
 ('one',14.8,20.1,3.4,'01 / SAVE TARGET 1','Save target 1 with your pen','Long-press at the destination.\nTap the target icon, then choose 1.'),
 ('two',27.2,32.0,3.4,'02 / SAVE TARGET 2','Save a second destination','Long-press, tap the target icon,\nthen choose 2.'),
 ('open-one',35.3,37.6,3.0,'03 / OPEN TARGET 1','Swipe down with two fingers','Target 1 opens in split view.'),
 ('resize',37.6,41.5,2.8,'04 / ADJUST THE VIEW','Drag the divider to resize','Give either pane the space you need.'),
 ('button-two',41.6,43.2,2.8,'05 / SWITCH TARGETS','Tap button 2','Switch the open split pane to target 2.'),
 ('close',43.2,44.25,2.5,'06 / CLOSE THE SPLIT VIEW','Tap the X','Return to one full page.'),
 ('open-two',44.25,46.3,3.0,'07 / OPEN TARGET 2','Swipe down with three fingers','Target 2 opens directly in split view.'),
 ('select',50.7,57.3,3.4,'08 / LINK SELECTED TEXT','Select text, then tap Link','Choose Another Page in PDF.'),
 ('destination',59.0,61.0,2.8,'08 / CHOOSE A DESTINATION','Select page 3','Create a link to that page.'),
 ('follow',61.6,64.1,2.6,'09 / FOLLOW YOUR LINK','Tap the new text link','Jump straight to the linked page.'),
 ('back',65.5,67.8,3.0,'10 / RETURN TO YOUR READING','Swipe right with two fingers','Go back to where you were before the jump.'),
 ('ending',42.4,42.4,3.2,'KEEP YOUR PLACE','Your references, always close','Two fingers down: target 1.\nThree fingers down: target 2.'),
]
# Give longer explanations extra reading time before the unchanged fade.
steps=[(name,a,b,max(3.8,pause+(1.6 if '\n' in sub or len(title+' '+sub)>95 else 1.0)),k,title,sub) for name,a,b,pause,k,title,sub in steps]
def label(s,size,x,y,b=False,color='0x1c2029'):
 p=r/f'text-{label.count}.txt';label.count+=1;p.write_text(s)
 return f"drawtext=fontfile='{bold if b else font}':textfile='{p}':fontsize={size}:fontcolor={color}:x='{x}':y='{y}'"
label.count=0
stage=["pad=1080:1800:90:158:color=0xf4f5f7",'drawbox=x=89:y=157:w=902:h=1372:color=0xd6dae0:t=1',label('P&P PDF READER',23,90,40,True,'0xa90f20'),label('Create links. Read in split view.',43,90,78,True),label('Recorded on iPad  •  Touch cues added for clarity',19,90,1750,color='0x737b89')]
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
  if name=='one':
   cue(vf,15.35-a,.685,.064,True);cue(vf,17.2-a,.813,.039);cue(vf,18.65-a,.525,.039)
  if name=='two':cue(vf,29.8-a,.59,.257);cue(vf,31.2-a,.1333,.257)
  if name=='open-one':swipe(vf,.03,.60,2,'down')
  if name=='open-two':swipe(vf,.03,.42,3,'down')
  if name=='button-two':cue(vf,.20,.395,.297)
  if name=='close':cue(vf,.18,.5,.32)
  if name=='select':
   cue(vf,51.8-a,.61,.334,True);cue(vf,53.6-a,.46,.303);cue(vf,56.55-a,.74,.237)
  if name=='destination':cue(vf,.60,.615,.235)
  if name=='follow':cue(vf,.70,.60,.334)
  if name=='back':swipe(vf,.15,.80,2,'right')
  if name=='resize':
   e="between(t,0.50,1.40)";pr='clip((t-0.50)/0.9,0,1)'
   vf.append(label('○',62,750,f'158+1370*(.286+.034*{pr})-text_h/2',color='0xc51b2b')+f":enable='{e}'")
  act=r/f'{i:02}-action.mp4';run(['-ss',str(a),'-i',str(src),'-vf',','.join(vf),'-frames:v',str(round((b-a)*30))]+enc+[str(act)])
  segments.append(act);off+=round((b-a)*30)/30
 print('Rendered',name,flush=True)
(r/'concat.txt').write_text('\n'.join(f"file '{p}'" for p in segments))
video=out/'02-links-and-split-view-centered-legends-readable.mp4'
run(['-f','concat','-safe','0','-i',str(r/'concat.txt'),'-c','copy','-movflags','+faststart',str(video)])
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'02-links-and-split-view-centered-legends-readable.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{s}' for a,b,s in captions)+'\n')
(root/'centered-legends-edit-notes.json').write_text(json.dumps({'duration':off,'steps':notes,'method':'Freeze, centered explanation, fade out, resume with gesture cues. No legends during actions.'},indent=2))
run(['-ss','1','-i',str(video),'-frames:v','1',str(out/'02-links-and-split-view-centered-legends-readable-poster.png')])
run(['-i',str(video),'-vf','fps=1/4.5,scale=270:-1,tile=4x4','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')])
run(['-i',str(video),'-f','null','-'])
print('COMPLETE',round(off,2),video)
