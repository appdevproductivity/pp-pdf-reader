from pathlib import Path
import subprocess,json,shutil
import imageio_ffmpeg
r=Path('/private/tmp/pp-edge-edit')
out=Path(__file__).resolve().parent/'edited'
r.mkdir(parents=True,exist_ok=True)
out.mkdir(parents=True,exist_ok=True)
f=imageio_ffmpeg.get_ffmpeg_exe();src=Path(__file__).resolve().parent/'originals/01-edge-regions.MP4'
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
# Times refer to the original recording. Nothing is changed in the app.
clips=[(1.0,11.15,1.0),(28.2,33.3,1.0),(35.0,42.5,0.8),(44.0,46.7,1.0),(47.5,50.3,1.0),(52.0,53.5,1.0)]
filters=[];off=0;timeline=[]
segments=[]
for i,(a,b,speed) in enumerate(clips):
 segment=r/f'segment-{i}.mp4';d=(b-a)/speed
 vf0=f'scale=900:1370,setsar=1,fps=30,setpts=(PTS-STARTPTS)/{speed},fps=30,tpad=stop_mode=clone:stop_duration=1'
 subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss',str(a),'-i',str(src),'-t',str(d),'-vf',vf0,'-an','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',str(segment)],check=True)
 segments.append(segment)
 timeline.append({'original_start':a,'original_end':b,'speed':speed,'edited_start':off});off+=d
still=r/'ending.png'
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss','8.5','-i',str(src),'-vf','scale=900:1370','-frames:v','1',str(still)],check=True)
segment=r/'end.mp4'
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-loop','1','-framerate','30','-i',str(still),'-t','5','-an','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',str(segment)],check=True)
segments.append(segment)
(r/'segments.txt').write_text('\n'.join(f"file '{p}'" for p in segments))
base=r/'base.mp4'
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(r/'segments.txt'),'-c','copy',str(base)],check=True)
filters.append('[0:v]pad=1080:1800:90:158:color=0xf4f5f7[stage]')
endstart=off;duration=off+5
vf=[]
def text(label,size,x,y,color='0x1c2029',enable=None,heavy=False):
 p=r/f'label-{len(vf)}.txt';p.write_text(label)
 vf.append(f"drawtext=fontfile='{bold if heavy else font}':textfile='{p}':fontsize={size}:fontcolor={color}:x={x}:y={y}"+(f":enable='{enable}'" if enable else ''))
# Quiet, consistent stage: footage remains unobscured, instructions sit below it.
vf.append('drawbox=x=89:y=157:w=902:h=1372:color=0xd6dae0:t=1')
text('P&P PDF READER',23,90,40,'0xa90f20',heavy=True)
text('Navigate with edge regions',43,90,78,heavy=True)
vf.append('drawbox=x=90:y=1568:w=900:h=156:color=white:t=fill')
vf.append('drawbox=x=90:y=1568:w=5:h=156:color=0xc51b2b:t=fill')
text('Recorded on iPad  •  Touch cues added for clarity',19,90,1750,'0x737b89')
# Action titles and supporting legends (edited time).
scenes=[
 (0,2.1,'READ WITHOUT DISTRACTIONS','Navigate from the page edges','Tap, double-tap, or long-press an edge region.'),
 (2.1,4.4,'01 / SET UP YOUR REGIONS','Open Settings from the edge','Double-tap the upper-right corner.'),
 (4.4,10.15,'01 / SET UP YOUR REGIONS','Reveal the touch regions','Settings > Edge Regions > Show Edge Regions'),
 (10.15,15.25,'02 / KEEP THE PAGE CLEAR','Hide the guides. Keep the controls.','The regions still work when they are invisible.'),
 (15.25,17.6,'03 / TURN PAGES','Tap the right edge','Move to the next page.'),
 (17.6,20.15,'03 / TURN PAGES','Tap the left edge','Return to the previous page.'),
 (20.15,22.1,'04 / JUMP THROUGH THE PDF','Double-tap the right edge','Jump straight to the last page.'),
 (22.1,24.625,'04 / JUMP THROUGH THE PDF','Double-tap the left edge','Return to the first page.'),
 (24.625,27.325,'05 / REACH YOUR DOCUMENTS','Tap the upper-left corner','Return to the document folder.'),
 (27.325,31.625,'06 / FIND YOUR PLACE','Long-press the upper-left corner','Open the Table of Contents.'),
 (endstart,duration,'MAKE IT YOURS','All regions are fully configurable','Choose the actions and region sizes in Settings.')]
for a,b,k,title,sub in scenes:
 e=f'gte(t,{a:.4f})*lt(t,{b:.4f})'
 text(k,18,120,1587,'0xa90f20',e,True)
 text(title,34 if len(title)<38 else 31,120,1620,enable=e,heavy=True)
 text(sub,24,120,1677,'0x5a6373',e)
# Illustrative cues, aligned to the recorded action and the documented regions.
# Coordinates are normalized within the source screen, after display rotation.
def cue(a,x,y,kind='tap',region=False):
 cx=90+900*x;cy=158+1370*y
 if region:
  rx=90 if x<.5 else 935
  ry=158 if y<.1 else 158+1370*.10
  rh=105 if y<.1 else 1370*.40
  vf.append(f"drawbox=x={rx}:y={ry}:w=55:h={rh}:color=0xc51b2b@0.14:t=fill:enable='between(t,{a-.12:.4f},{a+.65:.4f})'")
 pulses=[0,.24] if kind=='double' else [0]
 for delta in pulses:
  t=a+delta;length=.7 if kind=='hold' else .32
  e=f'between(t,{t:.4f},{t+length:.4f})'
  # A white center keeps the red ring legible against both dark and light UI.
  text('●',46,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','white@0.85',e)
  text('○',80,f'{cx}-(text_w/2)',f'{cy}-(text_h/2)','0xc51b2b',e)
cue(2.42,.965,.04,'double',True)
cue(6.15,.795,.319)
cue(13.5,.795,.319)
cue(16.1,.965,.30,region=True)
cue(17.7,.035,.30,region=True)
cue(20.30,.965,.30,'double',True)
cue(22.20,.035,.30,'double',True)
cue(25.30,.035,.04,region=True)
cue(27.70,.035,.04,'hold',True)
filters.append('[stage]'+','.join(vf)+'[final]')
(r/'filter.txt').write_text(';\n'.join(filters))
video=out/'01-edge-regions-polished.mp4'
cmd=[f,'-hide_banner','-y','-i',str(base),'-filter_complex_script',str(r/'filter.txt'),'-map','[final]','-an','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(video)]
with (r/'encode.log').open('w') as log:subprocess.run(cmd,check=True,stdout=log,stderr=log)
def tc(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02}.{m%1000:03}'
(out/'01-edge-regions-polished.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n{title}. {sub}' for a,b,k,title,sub in scenes)+'\n')
(out/'edit-notes.json').write_text(json.dumps({'source':'/Users/diogo/Downloads/01-edge-regions.MP4','duration':duration,'timeline':timeline,'end_card_start':endstart,'legends':scenes,'touch_cues':'Illustrative edge touch locations, synchronized to the recorded actions.'},indent=2))
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-ss','1','-i',str(video),'-frames:v','1','-pix_fmt','yuvj420p',str(out/'01-edge-regions-poster.jpg')],check=True)
subprocess.run([f,'-hide_banner','-loglevel','error','-y','-i',str(video),'-vf','fps=1/3,scale=270:-1,tile=5x3','-frames:v','1','-pix_fmt','yuvj420p',str(r/'review.jpg')],check=True)
print(json.dumps({'path':str(video),'seconds':duration,'size_bytes':video.stat().st_size}))
