"""Render the supplied iPad recording. This script edits media only."""
from pathlib import Path
import subprocess,json
import imageio_ffmpeg
root=Path(__file__).resolve().parent
r=Path('/private/tmp/pp-links-edit');r.mkdir(parents=True,exist_ok=True)
out=root/'edited';out.mkdir(exist_ok=True)
src=root/'originals/02-links-and-split-view.MP4'
f=imageio_ffmpeg.get_ffmpeg_exe()
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
# Normalize the complete VFR recording once, before seeking, so cue times stay stable.
original=src
src=r/'normalized.mp4'
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(original),'-vf','scale=900:1370,setsar=1,fps=30','-an','-c:v','libx264','-crf','17','-preset','fast',str(src)],check=True)
# name, source in, source out (or hold duration), freeze, kicker, title, subtitle
clips=[
 ('intro',37.8,2,True,'LINKS & SPLIT VIEW','Keep two places in view','Save targets, link text, and read side by side.'),
 ('pencil',14.8,17.1,False,'01 / SAVE TARGET 1','Long-press with your pen','Open the context menu at the destination.'),
 ('icon-hold',17.0,1.1,True,'01 / SAVE TARGET 1','Tap the target icon','Then choose a numbered destination.'),
 ('icon',17.1,18.4,False,'01 / SAVE TARGET 1','Tap the target icon','Then choose a numbered destination.'),
 ('one-hold',18.4,1.6,True,'01 / SAVE TARGET 1','Choose target 1','Save this page and position as target 1.'),
 ('save-one',18.4,20.1,False,'01 / SAVE TARGET 1','Choose target 1','Save this page and position as target 1.'),
 ('second-target',27.2,30.7,False,'02 / SAVE TARGET 2','Add another destination','Long-press with the pen, then tap the target icon.'),
 ('two-hold',30.7,1.6,True,'02 / SAVE TARGET 2','Choose target 2','Save a second place to open in split view.'),
 ('save-two',30.7,32.0,False,'02 / SAVE TARGET 2','Choose target 2','Save a second place to open in split view.'),
 ('gesture-one',35.3,2.2,True,'03 / OPEN TARGET 1','Swipe down with two fingers','This gesture opens target 1 in split view.'),
 ('open-one',35.3,37.6,False,'03 / OPEN TARGET 1','Swipe down with two fingers','Target 1 opens above your current page.'),
 ('resize',37.6,41.5,False,'04 / ADJUST THE VIEW','Drag the divider to resize','Give either pane the space you need.'),
 ('button-hold',41.6,1.6,True,'05 / SWITCH TO TARGET 2','Tap the numbered button 2','Switch the open split pane to target 2.'),
 ('button-two',41.6,43.2,False,'05 / SWITCH TO TARGET 2','Tap the numbered button 2','Switch the open split pane to target 2.'),
 ('close',43.2,44.25,False,'06 / OPEN TARGET 2 DIRECTLY','Close the split view','Tap the X to return to one full page.'),
 ('gesture-two',44.25,2.2,True,'06 / OPEN TARGET 2 DIRECTLY','Swipe down with three fingers','This gesture opens target 2 directly.'),
 ('open-two',44.25,46.3,False,'06 / OPEN TARGET 2 DIRECTLY','Swipe down with three fingers','Target 2 opens above your current page.'),
 ('select',50.7,57.3,False,'07 / CREATE A LINK FROM TEXT','Select text, then tap Link','Choose Another Page in PDF.'),
 ('picker-hold',58.9,1.5,True,'07 / CREATE A LINK FROM TEXT','Choose the destination page','Select page 3 to create the link.'),
 ('destination',59.0,61.0,False,'07 / CREATE A LINK FROM TEXT','Choose the destination page','Select page 3 to create the link.'),
 ('follow',61.6,64.1,False,'08 / FOLLOW THE LINK','Tap your new text link','Jump straight to the linked page.'),
 ('back',65.5,67.8,False,'08 / RETURN TO YOUR READING','Swipe right with two fingers','Go back to where you were before the jump.'),
 ('ending',42.4,2.5,True,'KEEP YOUR PLACE','Your references, always close','Two fingers down: target 1. Three fingers down: target 2.'),
]
segments=[];timeline=[];offsets={};off=0
for i,(name,a,b,freeze,*legend) in enumerate(clips):
 d=b if freeze else b-a;offsets[name]=off
 segment=r/f'segment-{i}.mp4'
 if freeze:
  still=r/f'{name}.png'
  subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss',str(a),'-i',str(src),'-vf','scale=900:1370','-frames:v','1',str(still)],check=True)
  cmd=[f,'-hide_banner','-loglevel','error','-y','-loop','1','-framerate','30','-i',str(still),]
 else:
  cmd=[f,'-hide_banner','-loglevel','error','-y','-ss',str(a),'-i',str(src),'-vf',f'scale=900:1370,setsar=1,setpts=PTS-STARTPTS,trim=duration={d},fps=30,tpad=stop_mode=clone:stop_duration=1']
 subprocess.run(cmd+['-frames:v',str(round(d*30)),'-an','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',str(segment)],check=True)
 segments.append(segment);timeline.append({'name':name,'original_start':a,'original_end':None if freeze else b,'edited_start':off,'duration':d,'freeze':freeze});off+=d
(r/'segments.txt').write_text('\n'.join(f"file '{p}'" for p in segments))
base=r/'base.mp4'
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(r/'segments.txt'),'-c','copy',str(base)],check=True)
def at(name,source):
 c=next(c for c in clips if c[0]==name);return offsets[name]+source-c[1]
scenes=[(offsets[c[0]],offsets[c[0]]+(c[2] if c[3] else c[2]-c[1]),*c[4:]) for c in clips]
vf=[]
def text(label,size,x,y,color='0x1c2029',enable=None,heavy=False):
 p=r/f'label-{len(vf)}.txt';p.write_text(label)
 vf.append(f"drawtext=fontfile='{bold if heavy else font}':textfile='{p}':fontsize={size}:fontcolor={color}:x='{x}':y='{y}'"+(f":enable='{enable}'" if enable else ''))
vf.append('drawbox=x=89:y=157:w=902:h=1372:color=0xd6dae0:t=1')
text('P&P PDF READER',23,90,40,'0xa90f20',heavy=True)
text('Create links. Read in split view.',43,90,78,heavy=True)
vf.append('drawbox=x=90:y=1568:w=900:h=156:color=white:t=fill')
vf.append('drawbox=x=90:y=1568:w=5:h=156:color=0xc51b2b:t=fill')
text('Recorded on iPad  •  Touch cues added for clarity',19,90,1750,'0x737b89')
for a,b,k,title,sub in scenes:
 e=f'gte(t,{a:.4f})*lt(t,{b:.4f})'
 text(k,18,120,1587,'0xa90f20',e,True)
 text(title,34 if len(title)<38 else 31,120,1620,enable=e,heavy=True)
 text(sub,22 if len(sub)>60 else 24,120,1677,'0x5a6373',e)
cues=[]
def cue(name,source,x,y,hold=False):
 t=at(name,source);cx=90+900*x;cy=158+1370*y;length=.65 if hold else .35
 e=f'between(t,{t:.4f},{t+length:.4f})'
 text('●',40,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','white@0.85',e)
 text('○',72,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','0xc51b2b',e)
 cues.append({'edited_time':t,'source_time':source,'position':[x,y],'kind':'hold' if hold else 'tap'})
# Cues are tied to the normalized footage or to clearly held explanation frames.
cue('pencil',15.35,.685,.064,True)
cue('icon-hold',17.65,.813,.039)
cue('one-hold',19.6,.525,.039)
cue('second-target',29.8,.59,.257)
cue('two-hold',31.9,.1333,.257)
cue('button-hold',42.8,.395,.297)
cue('close',43.45,.5,.32)
cue('select',51.8,.61,.334,True)
cue('select',53.6,.46,.303)
cue('select',56.55,.74,.237)
cue('destination',59.6,.615,.235)
cue('follow',62.3,.60,.334)
# Clearly grouped touch points move together during the explanation holds.
def swipe(name,count,direction):
 a=offsets[name]+.55;b=a+1.1
 progress=f'clip((t-{a:.5f})/{b-a:.5f},0,1)';e=f'between(t,{a:.5f},{b:.5f})'
 for i in range(count):
  if direction=='down':
   x=f'90+900*{.5+(i-(count-1)/2)*.11}-text_w/2'
   y=f'158+1370*(.22+.28*{progress})-text_h/2'
  else:
   x=f'90+900*(.28+.40*{progress})-text_w/2'
   y=f'158+1370*{.5+i*.08}-text_h/2'
  text('●',40,x,y,'white@0.85',e)
  text('○',72,x,y,'0xc51b2b',e)
 cues.append({'edited_start':a,'edited_end':b,'kind':f'{count}-finger swipe {direction}'})
swipe('gesture-one',2,'down')
swipe('gesture-two',3,'down')
swipe('back',2,'right')
# Follow the visible divider movement after target 1 has opened.
a=at('resize',38.1);b=at('resize',39.0)
e=f'between(t,{a:.4f},{b:.4f})';progress=f'clip((t-{a})/{b-a},0,1)'
text('○',62,'750',f'158+1370*(0.286+0.034*{progress})-text_h/2','0xc51b2b',e)
filters='[0:v]pad=1080:1800:90:158:color=0xf4f5f7,'+','.join(vf)+'[final]'
(r/'filter.txt').write_text(filters)
video=out/'02-links-and-split-view-polished.mp4'
with (r/'encode.log').open('w') as log:
 subprocess.run([f,'-hide_banner','-y','-i',str(base),'-filter_complex_script',str(r/'filter.txt'),'-map','[final]','-an','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(video)],check=True,stdout=log,stderr=log)
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'02-links-and-split-view-polished.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{title}. {sub}' for a,b,k,title,sub in scenes)+'\n')
(root/'edit-notes.json').write_text(json.dumps({'source':str(original),'duration':off,'timeline':timeline,'legends':scenes,'touch_cues':cues,'notes':'Original recording preserved. Illustrative touch cues. Silent edit. No app source changes.'},indent=2))
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss','0.7','-i',str(video),'-frames:v','1','-pix_fmt','yuvj420p',str(out/'02-links-and-split-view-poster.jpg')],check=True)
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(video),'-vf','fps=1/3.5,scale=270:-1,tile=4x4','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')],check=True)
subprocess.run([f,'-hide_banner','-loglevel','error','-i',str(video),'-f','null','-'],check=True)
print(json.dumps({'video':str(video),'duration':off,'bytes':video.stat().st_size}))
