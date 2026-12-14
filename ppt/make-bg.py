# Original backgrounds for the big-screen slides (1920x1080). Run: python3 make-bg.py
import cairocffi as cairo, math, random
W,H=1920,1080
GOLD=(0.91,0.78,0.47)
def base(ctx,cx,cy,inner,outer):
    g=cairo.RadialGradient(cx,cy,0,cx,cy,1300);g.add_color_stop_rgb(0,*inner);g.add_color_stop_rgb(1,*outer)
    ctx.set_source(g);ctx.paint()
def rings(ctx,cx,cy,r0,n,alpha):
    for i in range(n):
        r=r0+i*34;ctx.set_source_rgba(*GOLD,alpha*(1-i/n));ctx.set_line_width(1.4 if i%3 else 2.4)
        ctx.arc(cx,cy,r,0,2*math.pi);ctx.stroke()
def spiral(ctx,x,y,r,turns,dirn=1):
    ctx.new_sub_path();steps=80
    for k in range(steps+1):
        t=k/steps*turns*2*math.pi;rr=r*(1-k/steps*0.85);a=dirn*t
        px,py=x+rr*math.cos(a),y+rr*math.sin(a)
        (ctx.move_to if k==0 else ctx.line_to)(px,py)
def cloud(ctx,x,y,s,flip=1,alpha=.9):
    ctx.save();ctx.translate(x,y);ctx.scale(s*flip,s)
    ctx.set_source_rgba(*GOLD,alpha);ctx.set_line_width(3/s*1.6);ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # three curls on a flowing base line
    ctx.move_to(-120,30);ctx.curve_to(-60,40,40,40,130,22);ctx.stroke()
    for cx,cy,r,d in [(-70,0,30,1),(5,-22,42,-1),(85,-2,28,1)]:
        spiral(ctx,cx,cy,r,1.6,d);ctx.stroke()
    ctx.move_to(-100,30);ctx.curve_to(-110,10,-95,-5,-70,-30);ctx.stroke()
    ctx.move_to(110,24);ctx.curve_to(130,10,125,-20,100,-30);ctx.stroke()
    ctx.restore()
def frame(ctx,m=34,alpha=.85):
    ctx.set_source_rgba(*GOLD,alpha);ctx.set_line_width(2);ctx.rectangle(m,m,W-2*m,H-2*m);ctx.stroke()
    ctx.set_line_width(1);ctx.rectangle(m+10,m+10,W-2*m-20,H-2*m-20);ctx.stroke()
    # corner keys (回紋-like)
    for sx,sy in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        ox=m if sx>0 else W-m;oy=m if sy>0 else H-m
        ctx.set_line_width(2.2);ctx.move_to(ox,oy+sy*70);ctx.line_to(ox+sx*26,oy+sy*70);ctx.line_to(ox+sx*26,oy+sy*26);ctx.line_to(ox+sx*70,oy+sy*26);ctx.line_to(ox+sx*70,oy);ctx.stroke()
        ctx.rectangle(ox+sx*40-6,oy+sy*40-6,12,12);ctx.fill()
def sparkles(ctx,n,seed,alpha=.6,area=None):
    rnd=random.Random(seed)
    for _ in range(n):
        x=rnd.uniform(60,W-60);y=rnd.uniform(60,H-60)
        if area and not area(x,y):continue
        r=rnd.uniform(1,3.2);ctx.set_source_rgba(*GOLD,rnd.uniform(.15,alpha));ctx.arc(x,y,r,0,2*math.pi);ctx.fill()
        if r>2.8:
            ctx.set_line_width(1);ctx.move_to(x-9,y);ctx.line_to(x+9,y);ctx.move_to(x,y-9);ctx.line_to(x,y+9);ctx.stroke()
def rays(ctx,cx,cy,n,alpha):
    for i in range(n):
        a=i/n*2*math.pi;w=math.pi/n*0.5
        ctx.move_to(cx,cy);ctx.arc(cx,cy,1500,a-w,a+w);ctx.close_path()
        g=cairo.RadialGradient(cx,cy,0,cx,cy,1100);g.add_color_stop_rgba(0,*GOLD,alpha);g.add_color_stop_rgba(1,*GOLD,0)
        ctx.set_source(g);ctx.fill()
def glow(ctx,cx,cy,r,alpha):
    g=cairo.RadialGradient(cx,cy,0,cx,cy,r);g.add_color_stop_rgba(0,1,.85,.55,alpha);g.add_color_stop_rgba(1,1,.85,.55,0);ctx.set_source(g);ctx.paint()
def save(name,draw):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);ctx=cairo.Context(s);ctx.set_antialias(cairo.ANTIALIAS_BEST);draw(ctx);s.write_to_png(name)

def cover(ctx):
    base(ctx,W/2,H*0.45,(0.55,0.07,0.11),(0.16,0.02,0.04))
    glow(ctx,W/2,H*0.42,620,.16);rings(ctx,W/2,H*0.42,250,14,.22);sparkles(ctx,260,7,.7)
    frame(ctx);cloud(ctx,250,190,1.15,1);cloud(ctx,W-250,190,1.15,-1);cloud(ctx,210,H-170,.9,1,.6);cloud(ctx,W-210,H-170,.9,-1,.6)
def main(ctx):
    base(ctx,W*0.72,H*0.35,(0.42,0.05,0.09),(0.13,0.02,0.035))
    rings(ctx,W*0.97,H*1.05,300,16,.12);sparkles(ctx,110,3,.45,lambda x,y:x>W*0.55 or y>H*0.86)
    frame(ctx,alpha=.7);cloud(ctx,W-230,150,.75,-1,.55)
def prize(ctx):
    base(ctx,W/2,H*0.42,(0.62,0.10,0.10),(0.16,0.02,0.04))
    rays(ctx,W/2,H*0.42,28,.13);glow(ctx,W/2,H*0.42,700,.22);sparkles(ctx,420,11,.85)
    frame(ctx);cloud(ctx,240,180,1.0,1);cloud(ctx,W-240,180,1.0,-1)
save('bg-cover.png',cover);save('bg-main.png',main);save('bg-prize.png',prize)
