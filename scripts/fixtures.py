import sys, pathlib,subprocess,json,urllib.request
from PIL import Image,ImageDraw
for label,x in [('first',146),('last',430)]:
    img=Image.new('RGB',(576,320),'#edece6')
    draw=ImageDraw.Draw(img)
    draw.ellipse((x-55,192,x+62,209),'#bbbaba')
    draw.ellipse((x-48,106,x+48,202),'#2857bb')
    draw.ellipse((x-28,122,x-10,138),'#abcaff')
    path=pathlib.Path('studio-'+label+'.png')
    with path.open('xb') as f:img.save(f,format='PNG')
    try:
        response=json.loads(subprocess.check_output(['curl.exe','-fsS','-F','image=@'+str(path),'http://127.0.0.1:8188/upload/image']))
        if response['name']!=path.name:sys.exit('Existing input, check '+str(response))
    finally:path.unlink()

