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
# Source times in seconds, displayed at normal speed. Freezes are presentation holds.
clips=[
 ('intro',37.8,2,True),
 ('pencil',14.8,20.1,False),
 ('second-target',27.5,32.7,False),
 ('split',34.8,42.0,False),
 ('close',43.8,44.8,False),
 ('select',50.7,57.3,False),
 ('picker-hold',59.0,1.3,True),
 ('destination',59.0,61.0,False),
 ('follow',61.6,64.0,False),
 ('back',65.5,67.8,False),
 ('ending',41.5,3,True),
]
segments=[];timeline=[];offsets={};off=0
for i,(name,a,b,freeze) in enumerate(clips):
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
scenes=[
 (0,offsets['pencil'],'LINKS & SPLIT VIEW','Keep two places in view','Save targets, link text, and read side by side.'),
 (offsets['pencil'],at('pencil',17.3),'01 / SAVE A TARGET WITH THE PEN','Long-press with your pen','Open the context menu at the destination.'),
 (at('pencil',17.3),offsets['second-target'],'01 / SAVE A TARGET WITH THE PEN','Choose the target icon, then slot 1','Save this place for quick access in split view.'),
 (offsets['second-target'],offsets['split'],'02 / ADD ANOTHER DESTINATION','Save a second target','Repeat on another page and choose slot 2.'),
 (offsets['split'],at('split',37.6),'03 / READ SIDE BY SIDE','Open a target in split view','Keep the linked page above your current page.'),
 (at('split',37.6),at('split',39.8),'03 / READ SIDE BY SIDE','Drag the divider to resize','Give either pane the space you need.'),
 (at('split',39.8),offsets['select'],'03 / READ SIDE BY SIDE','Switch between saved targets','Use the numbered buttons. Close with the X.'),
 (offsets['select'],at('select',53.7),'04 / CREATE A LINK FROM TEXT','Select the text, then tap Link','Turn a passage into a link to another page.'),
 (at('select',53.7),offsets['picker-hold'],'04 / CREATE A LINK FROM TEXT','Choose Another Page in PDF','Connect the selected text to a destination.'),
 (offsets['picker-hold'],offsets['follow'],'04 / CREATE A LINK FROM TEXT','Choose the destination page','Select page 3 to create the link.'),
 (offsets['follow'],offsets['back'],'05 / FOLLOW THE LINK','Tap your new text link','Jump straight to the linked page.'),
 (offsets['back'],offsets['ending'],'05 / RETURN TO YOUR READING','Swipe right with two fingers','Go back to where you were before the jump.'),
 (offsets['ending'],off,'KEEP YOUR PLACE','Your references, always close','Save targets or link selected text to another page.'),
]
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
 text(sub,24,120,1677,'0x5a6373',e)
cues=[]
def cue(name,source,x,y,hold=False):
 t=at(name,source);cx=90+900*x;cy=158+1370*y;length=.65 if hold else .35
 e=f'between(t,{t:.4f},{t+length:.4f})'
 text('●',40,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','white@0.85',e)
 text('○',72,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','0xc51b2b',e)
 cues.append({'edited_time':t,'source_time':source,'position':[x,y],'kind':'hold' if hold else 'tap'})
cue('pencil',15.25,.685,.064,True)
cue('pencil',17.1,.813,.039)
cue('pencil',18.6,.525,.039)
cue('second-target',27.55,.20,.285,True)
cue('second-target',29.65,.59,.257)
cue('second-target',31.4,.095,.257)
# Only indicate recorded controls; do not invent a gesture for opening split view.
cue('split',40.0,.395,.297)
cue('close',43.9,.5,.32)
cue('select',51.6,.61,.334,True)
cue('select',53.5,.46,.303)
cue('select',56.4,.74,.237)
cue('destination',59.05,.615,.235)
cue('follow',61.8,.60,.334)
# Resize cue: a light trace beside the divider avoids covering its controls.
a=at('split',38.0);b=at('split',39.2)
e=f'between(t,{a:.4f},{b:.4f})';progress=f'clip((t-{a})/{b-a},0,1)'
text('○',62,'750',f'158+1370*(0.286+0.034*{progress})-text_h/2','0xc51b2b',e)
vf.append(f"drawbox=x=770:y=550:w=3:h=48:color=0xc51b2b@0.4:t=fill:enable='{e}'")
# Two visible touch points moving together illustrate the return gesture.
a=at('back',65.7);b=at('back',66.4);progress=f'clip((t-{a})/{b-a},0,1)';e=f'between(t,{a},{b})'
for y in [.52,.60]:
 text('●',40,f'90+900*(0.3+0.4*{progress})-text_w/2',f'158+1370*{y}-text_h/2','white@0.85',e)
 text('○',72,f'90+900*(0.3+0.4*{progress})-text_w/2',f'158+1370*{y}-text_h/2','0xc51b2b',e)
 cues.append({'edited_start':a,'edited_end':b,'kind':'two-finger swipe right'})
filters='[0:v]pad=1080:1800:90:158:color=0xf4f5f7,'+','.join(vf)+'[final]'
(r/'filter.txt').write_text(filters)
video=out/'02-links-and-split-view-polished.mp4'
with (r/'encode.log').open('w') as log:
 subprocess.run([f,'-hide_banner','-y','-i',str(base),'-filter_complex_script',str(r/'filter.txt'),'-map','[final]','-an','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(video)],check=True,stdout=log,stderr=log)
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'02-links-and-split-view-polished.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{title}. {sub}' for a,b,k,title,sub in scenes)+'\n')
(root/'edit-notes.json').write_text(json.dumps({'source':str(src),'duration':off,'timeline':timeline,'legends':scenes,'touch_cues':cues,'notes':'Original recording preserved. Illustrative touch cues. Silent edit. No app source changes.'},indent=2))
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss','0.7','-i',str(video),'-frames:v','1','-pix_fmt','yuvj420p',str(out/'02-links-and-split-view-poster.jpg')],check=True)
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(video),'-vf','fps=1/2.5,scale=270:-1,tile=4x4','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')],check=True)
subprocess.run([f,'-hide_banner','-loglevel','error','-i',str(video),'-f','null','-'],check=True)
print(json.dumps({'video':str(video),'duration':off,'bytes':video.stat().st_size}))
