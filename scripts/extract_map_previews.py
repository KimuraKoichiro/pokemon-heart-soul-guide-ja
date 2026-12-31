import struct, argparse, hashlib, base64, io, json, pathlib, numpy as np
from PIL import Image
r=b''
def off(p): return p-0x8000000
def read(o,n):return struct.unpack_from('<'+'I'*n,r,o)
def smol(p):
 o=off(p); a,b=read(o,2); mode=a&15; size=((a>>4)&0x3fff)*4; syms=a>>18; lo=b>>19
 if r[o]==0x10:
  size=int.from_bytes(r[o+1:o+4],'little'); out=bytearray(); i=o+4
  while len(out)<size:
   flags=r[i];i+=1
   for bit in range(7,-1,-1):
    if len(out)>=size:break
    if flags&(1<<bit):
     n=(r[i]>>4)+3;d=((r[i]&15)<<8|r[i+1])+1;i+=2
     for _ in range(n):out.append(out[-d])
    else:out.append(r[i]);i+=1
  return np.frombuffer(bytes(out[:size]),dtype=np.uint8)
 if mode!=1: raise ValueError((mode,hex(p)))
 sym=struct.unpack_from('<'+'H'*syms,r,o+8); ops=r[o+8+syms*2:o+8+syms*2+lo]; out=[];i=j=0
 def var():
  nonlocal i
  x=ops[i];i+=1
  if x&128: x=(x&127)|(ops[i]<<7);i+=1
  return x
 while i<len(ops):
  n,d=var(),var()
  if n:
   out.append(sym[j]);j+=1
   for _ in range(n):out.append(out[-d])
  else:out.extend(sym[j:j+d]);j+=d
 assert len(out)*2==size,(len(out)*2,size)
 return np.frombuffer(struct.pack('<'+'H'*len(out),*out),dtype=np.uint8)
def render(o):
 layout,ev,sc,con=read(o,4);w,h,b,m,p,s=read(off(layout),6)
 tile=[]; meta=[]; pal=[]
 for t,count in [(p,640),(s,384)]:
  gfx,pa,me,at,cb=read(off(t)+4,5);g=smol(gfx) if r[off(t)]&1 else np.frombuffer(r[off(gfx):off(gfx)+count*32],dtype=np.uint8)
  g=np.pad(g,(0,max(0,count*32-len(g))))[:count*32]; g=np.stack((g&15,g>>4),axis=-1).reshape(count,8,8);tile.append(g)
  meta.append(np.frombuffer(r,dtype='<u2',count=count*8,offset=off(me)).reshape(count,8))
  pal.append(np.frombuffer(r,dtype='<u2',count=16*13,offset=off(pa)).reshape(13,16))
 tiles=np.concatenate(tile); metas=np.concatenate(meta); pals=np.concatenate([pal[0][:7],pal[1][7:]])
 pals=np.stack((pals&31,(pals>>5)&31,(pals>>10)&31),axis=-1).astype(np.uint16)*255//31
 grid=np.frombuffer(r,dtype='<u2',count=w*h,offset=off(m)).reshape(h,w)&1023
 out=np.zeros((h*16,w*16,3),np.uint8);cache={}
 for y in range(h):
  for x in range(w):
   mi=int(grid[y,x])
   if mi not in cache:
    im=np.zeros((16,16,3),np.uint8)
    for j,t in enumerate(metas[mi]):
     g=tiles[t&1023];pn=t>>12
     if pn>=13:continue
     if t&1024:g=g[:,::-1]
     if t&2048:g=g[::-1]
     xx=j%2*8; yy=j%4//2*8; dst=im[yy:yy+8,xx:xx+8]; rgb=pals[pn,g]
     if j<4:dst[:]=rgb
     else:dst[g!=0]=rgb[g!=0]
    cache[mi]=im
   out[y*16:y*16+16,x*16:x*16+16]=cache[mi]
 return Image.fromarray(out)

# Only the exact supplied patched ROM is supported by this version.
# Pointers and formats are from its map header table; names are checked against
# the project's map-group ordering. These are static map previews, not live scenes.
GROUP_TABLE = 0x125f134
ROM_SHA = '9185a1ae70035148ea2326e20efba7df561094e140e2408f59923a9939801072'
def map_ptr(g,n):
 a,b=read(GROUP_TABLE+4*g,2)
 if not 0<=n<(b-a)//4: raise ValueError((g,n))
 return off(read(off(a)+n*4,1)[0])
def main():
 global r
 cli=argparse.ArgumentParser();cli.add_argument('rom',type=pathlib.Path);cli.add_argument('--output',type=pathlib.Path,default=pathlib.Path('site/map-previews'));a=cli.parse_args()
 r=a.rom.read_bytes()
 if hashlib.sha256(r).hexdigest()!=ROM_SHA:raise SystemExit('Unsupported ROM hash')
 spec=json.loads(pathlib.Path(__file__).with_name('map_preview_index.json').read_text())
 a.output.mkdir(parents=True,exist_ok=True)
 cache={};count=0
 for i,chapter in enumerate(spec):
  result=[]
  for g,n,label in chapter:
   key=(g,n)
   if key not in cache:
    im=render(map_ptr(g,n))
    # A reduced guide illustration, not a distributable tileset or map binary.
    im.thumbnail((960,960),Image.Resampling.NEAREST)
    buffer=io.BytesIO(); im.save(buffer,format='WEBP',lossless=True,method=4)
    cache[key]={'width':im.width,'height':im.height,'image':'data:image/webp;base64,'+base64.b64encode(buffer.getvalue()).decode()}
   result.append({'label':label,**cache[key]})
  (a.output/f'{i+1:02}.json').write_text(json.dumps(result,ensure_ascii=False,separators=(',',':')),encoding='utf8')
  count+=len(result)
 print(f'{count} chapter illustrations; {len(cache)} unique maps')
if __name__=='__main__':main()
