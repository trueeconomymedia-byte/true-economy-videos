import sys,os,subprocess,shutil,json
from concurrent.futures import ThreadPoolExecutor
SR="/tmp/tev/scripts"; sys.path.insert(0,SR)
sys.argv=["make_mapvs.py","/tmp/work/data.json","/tmp/work/main"]
src=open(SR+"/make_mapvs.py").read(); g={"__file__":SR+"/make_mapvs.py","__name__":"x"}
exec(compile(src,"mapvs","exec"),g); fr=g["frame"]
def fin(lv):
    s,_=fr(lv)
    a='y="1262" font-family="Bitter" font-weight="400" font-size="17" fill="#5A5A5A">Maps drawn the same size, not to scale'
    assert a in s; s=s.replace(a,'y="1232" font-family="Bitter" font-weight="400" font-size="19" fill="#5A5A5A">Maps are filled to each national share, not by region. Drawn the same size, not to scale')
    s=s.replace("Italy's","Italy’s").replace('y="1122" ','y="1146" ')
    # v2 (user 17 Dec): thick dash above the headline in light blue; everything but the note/footer moves down 26 px
    bg=f'<rect width="1080" height="1350" fill="#FAF7F0"/>'; assert bg in s
    s=s.replace(bg,bg+'<g transform="translate(0,26)"><rect x="66" y="38" width="96" height="9" fill="#B5CBE6"/>',1)
    n='<text x="66" y="1232"'; assert n in s; s=s.replace(n,'</g>'+n,1)
    return s
OUT="/mnt/user-data/outputs/uk-vs-italy-graduates-v2"
open(OUT+".svg","w").write(fin(1.0))
subprocess.run(["rsvg-convert","-h","2048",OUT+".svg","-o",OUT+"-fb.png"],check=True)
subprocess.run(["rsvg-convert","-w","1080",OUT+".svg","-o",OUT+"-ig.png"],check=True)
if len(sys.argv)>0 and os.environ.get("VID"):
    L=float(os.environ["LOOP_LEN"]); n=round(L*30); fd="/tmp/work/fr"; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
    def lvl(f):
        t=f/30
        if t<0.2: return 1.0
        u=min(max((t-0.4)/3.2,0),1); return u*u*(3-2*u)
    lv=[round(lvl(f),5) for f in range(n)]; uniq=sorted(set(lv))
    def rr(i):
        p=f"{fd}/u{i}.svg"; open(p,"w").write(fin(uniq[i])); subprocess.run(["rsvg-convert","-z","2",p,"-o",f"{fd}/u{i}.png"],check=True)
    with ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(rr,range(len(uniq))))
    for f,v in enumerate(lv): os.symlink(f"{fd}/u{uniq.index(v)}.png",f"{fd}/{f:04d}.png")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",fd+"/%04d.png","-i","/tmp/loop.wav","-vf","scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p,pad=2160:3840:0:570:0xFAF7F0","-c:v","libx264","-preset","slow","-crf","10","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","-c:a","aac","-b:a","256k","-t",str(n/30),"-movflags","+faststart",OUT+".mp4"],check=True)
    print("video",n/30,len(uniq))
