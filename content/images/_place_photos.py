# Places freely licensed real photos (Wikimedia Commons) on posts: featured image + captioned in-content image blocks.
# Usage: python3 _place_photos.py plan.json pick.json dl_dir work_dir
# plan: {post_id: [{file, slug, alt, role: featured|inline, before_h2, caption}]}
import json,sys,subprocess,re,os,html
PLAN=json.load(open(sys.argv[1])); PICK=json.load(open(sys.argv[2])); DL,WORK=sys.argv[3],sys.argv[4]; os.makedirs(WORK,exist_ok=True)
LIC={'CC BY 2.0':'by/2.0','CC BY 3.0':'by/3.0','CC BY 4.0':'by/4.0','CC BY-SA 2.0':'by-sa/2.0','CC BY-SA 3.0':'by-sa/3.0','CC BY-SA 4.0':'by-sa/4.0','CC0':'../publicdomain/zero/1.0'}
def wp(m,p,data=None,extra=None):
    c=['curl','-s','-m','180','-X',m,'https://buyingasst.com/wp-json/wp/v2/'+p]+(extra or [])
    if data is not None: c+=['-H','Content-Type: application/json','--data-binary',json.dumps(data)]
    return json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
def credit(o):
    l=o['lic']; lu=('https://creativecommons.org/licenses/'+LIC[l]+'/').replace('licenses/../','') if l in LIC else None
    ls=f'<a href="{lu}" rel="nofollow noopener" target="_blank">{l}</a>' if lu else l
    return f'Photo: {html.escape(o["artist"] or "Unknown")}, <a href="{o["page"]}" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, {ls}'
def local(title): return os.path.join(DL,re.sub(r'[^A-Za-z0-9]+','_',title[5:])[:80]+'.jpg')
done=json.load(open(os.path.join(WORK,'uploaded.json'))) if os.path.exists(os.path.join(WORK,'uploaded.json')) else {}
def upload(it):
    if it['slug'] in done: return done[it['slug']]
    o=PICK[it['file']]
    from PIL import Image, ImageOps
    im=ImageOps.exif_transpose(Image.open(local(it['file']))).convert('RGB')
    if it.get('crop'):
        a,b=map(int,it['crop'].split(':')); w,h=im.size; th=int(w*b/a)
        if th<=h: t=int((h-th)*it.get('cy',0.5)); im=im.crop((0,t,w,t+th))
        else: tw=int(h*a/b); l=(w-tw)//2; im=im.crop((l,0,l+tw,h))
    if im.width>1600: im=im.resize((1600,round(im.height*1600/im.width)))
    out=os.path.join(WORK,it['slug']+'.webp'); im.save(out,quality=82)
    r=wp('POST','media',extra=['-H','Content-Disposition: attachment; filename="'+it['slug']+'.webp"','-H','Content-Type: image/webp','--data-binary','@'+out])
    mid=r['id']; wp('POST',f'media/{mid}',{'alt_text':it['alt'],'caption':credit(o),'title':it['alt']})
    done[it['slug']]=(mid,r['source_url'],credit(o)); json.dump(done,open(os.path.join(WORK,'uploaded.json'),'w')); return done[it['slug']]
def block(mid,url,alt,cap):
    return (f'<!-- wp:image {{"id":{mid},"sizeSlug":"large","linkDestination":"none"}} -->\n<figure class="wp-block-image size-large"><img src="{url}" alt="{html.escape(alt)}" class="wp-image-{mid}"/>'
            f'<figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->\n\n')
for post,items in PLAN.items():
    typ='posts'; p=wp('GET',f'{typ}/{post}?context=edit'); raw=p['content']['raw']; upd={}
    for it in items:
        if not os.path.exists(local(it['file'])): print('missing',it['file']); continue
        mid,url,cr=upload(it)
        if it['role']=='featured': upd['featured_media']=mid; continue
        if f'wp-image-{mid}' in raw: continue
        cap=(it['caption']+' '+cr) if it.get('caption') else cr
        hs=[m.start() for m in re.finditer(r'<!-- wp:heading -->\s*<h2',raw)]; n=it.get('before_h2',1)
        pos=hs[min(n,len(hs)-1)]; raw=raw[:pos]+block(mid,url,it['alt'],cap)+raw[pos:]
    upd['content']=raw; r=wp('POST',f'{typ}/{post}',upd); print(post,r.get('id'),'featured',r.get('featured_media'),flush=True)
