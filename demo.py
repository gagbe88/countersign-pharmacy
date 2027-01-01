import subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
slides=[
('CounterSign Pharmacy','A deaf customer signs their prescription pickup. IRIS 5 confirms it safely.','CounterSign Pharmacy. A deaf customer signs their prescription pickup, and IRIS 5 confirms it safely.'),
('The problem','Handwritten notes at the counter are slow, error prone, and expose health details to the queue.','Handwritten notes are slow, error prone, and expose private health details to everyone in the queue.'),
('1. Sign to camera','Name: Adaeze Okafor   Item: Metformin   Dose: 500 mg twice daily','The customer signs their name, medicine and dose to the camera. IRIS 5 sign recognition transcribes it live.'),
('2. Safety checks','Name matched. Item matched. Dose matched. No negation. Confidence checked.','CounterSign checks name, item, dose and negation. Any mismatch, a not or no, or low confidence blocks release.'),
('3. Staff reply','Captions for the customer, and the IRIS 5 avatar signs the reply back.','Staff replies are captioned, and the IRIS 5 avatar signs the reply back to the customer.'),
('Privacy wipe','One tap stops camera and mic, closes WebRTC, clears every field. Nothing stored.','One tap wipes the session. Nothing is stored. CounterSign Pharmacy, built solo by Goodluck Agbe for the IRIS 5 hackathon.')]
font=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
for i,(t,b,n) in enumerate(slides):
    img=Image.new('RGB',(1280,720),(7,17,31)); d=ImageDraw.Draw(img)
    d.rectangle([0,0,1280,14],fill=(255,216,61))
    d.text((70,90),t,font=font(58),fill=(255,255,255))
    y=230
    for line in textwrap.wrap(b,42):
        d.text((70,y),line,font=font(36),fill=(190,220,255)); y+=52
    d.text((70,640),'CounterSign Pharmacy - IRIS 5 - sign-speak.com/hackathon',font=font(24),fill=(255,216,61))
    img.save(f's{i}.png')
    gTTS(n).save(f's{i}.mp3')
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f's{i}.mp3']))
    subprocess.run(['ffmpeg','-y','-loop','1','-i',f's{i}.png','-i',f's{i}.mp3','-t',str(dur+0.6),'-c:v','libx264','-pix_fmt','yuv420p','-r','24','-c:a','aac','-shortest',f'v{i}.mp4'],check=True)
open('list.txt','w').write(''.join(f"file 'v{i}.mp4'\n" for i in range(len(slides))))
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','demo.mp4'],check=True)
print('done')
