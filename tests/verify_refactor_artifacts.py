"""Verify captured native frames independently of the running Ren'Py process."""
from pathlib import Path
import argparse,json
from PIL import Image,ImageChops,ImageStat

def verify_cg(folder):
 old=Image.open(folder/'original_high.png').convert('RGB')
 new=Image.open(folder/'refactored_high.png').convert('RGB')
 if old.size!=new.size:raise RuntimeError('CG dimensions changed')
 diff=ImageChops.difference(old,new)
 if diff.getbbox():raise RuntimeError('High CG pixels differ')
 result=dict(ok=True,mode='RGB',size=old.size,max_difference=max(hi for lo,hi in diff.getextrema()),mean_difference=ImageStat.Stat(diff).mean)
 (folder/'cg_pixels.json').write_text(json.dumps(result),encoding='utf-8')
 return result

def verify_staging(folder):
 def pixels(path):
  data=Image.open(path).convert('RGB').resize((320,180)).tobytes()
  return list(zip(data[0::3],data[1::3],data[2::3]))
 first,last=pixels(folder/'gates.png'),pixels(folder/'square_after.png')
 vector=[b-a for aa,bb in zip(first,last) for a,b in zip(aa,bb)]
 initial=[a for aa in first for a in aa];denominator=sum(v*v for v in vector)
 blends=[]
 for path in sorted(folder.glob('dissolve_*.bmp')):
  current=[v for pixel in pixels(path) for v in pixel]
  alpha=sum((c-a)*v for c,a,v in zip(current,initial,vector))/denominator
  error=sum(abs(c-(a+alpha*v)) for c,a,v in zip(current,initial,vector))/len(vector)
  blends.append(dict(file=path.name,alpha=alpha,mean_error=error))
 if not any(.1<f['alpha']<.9 and f['mean_error']<3 for f in blends):raise RuntimeError('No blended dissolve frame')
 brightness=[sum(ImageStat.Stat(Image.open(p).convert('RGB')).mean)/3 for p in folder.glob('fade_*.bmp')]
 if not brightness or min(brightness)>1:raise RuntimeError('No black fade frame')
 native={}
 for prefix in ('appear','emotion','disappear','blackout'):
  a=[v for pixel in pixels(folder/(prefix+'_before.png')) for v in pixel]
  b=[v for pixel in pixels(folder/(prefix+'_after.png')) for v in pixel]
  delta=[y-x for x,y in zip(a,b)];den=sum(v*v for v in delta)
  if not den:raise RuntimeError('No visual change: '+prefix)
  frames=[]
  for path in sorted(folder.glob(prefix+'_*.bmp')):
   c=[v for pixel in pixels(path) for v in pixel]
   alpha=sum((z-x)*d for x,z,d in zip(a,c,delta))/den
   error=sum(abs(z-(x+alpha*d)) for x,z,d in zip(a,c,delta))/len(delta)
   frames.append(dict(file=path.name,alpha=alpha,mean_error=error))
  if not any(.1<f['alpha']<.9 and f['mean_error']<3 for f in frames):raise RuntimeError('No blended frame: '+prefix)
  native[prefix]=frames
 result=dict(ok=True,dissolve=blends,fade_min_brightness=min(brightness),native_sprite_and_blackout=native)
 (folder/'staging_pixels.json').write_text(json.dumps(result),encoding='utf-8')
 return result

def main():
 p=argparse.ArgumentParser();p.add_argument('--case',choices=('cg','staging'),required=True);p.add_argument('folder',type=Path);a=p.parse_args()
 print(json.dumps((verify_cg if a.case=='cg' else verify_staging)(a.folder)))
if __name__=='__main__':main()
