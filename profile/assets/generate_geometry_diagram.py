"""Chariot geometry drawing: camera mount translations from base_link.

base_link = midpoint of the rear axle. X forward, Y left, Z up (REP 103). Metres.
Geometry comes from the 22 Nov 2026 tape / caliper photos. X positions were
solved from several photos together, using the tape readings for scale.
Translations are to the centreline of the tube each camera clamps to. When the
bracket design is known, put its tube-to-optical-centre offset in BRACKET.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon

R_REAR = .3175 / 2            # nominal 12.5 in tyre -> axle height above floor
R_CAST = .2032 / 2            # nominal 8 in caster
TRACK, TYRE_W = .565, .060    # tape, rear wheels
SWIVEL_X, SWIVEL_Y, TRAIL = .630, .280, .060
TUBE_FRONT_MOUNT = (.425, .290, .500)   # foremost point of armrest loop
TUBE_REAR_MOUNT = (-.005, .210, .700)   # bare back tube just below the handle foam
BRACKET = {'F': (0, 0, 0), 'R': (0, 0, 0)}   # left side (dx, dy, dz); dy is mirrored

def cam(mount, off, side):
    return (mount[0] + off[0], side * (mount[1] + off[1]), mount[2] + off[2])

bg='#F5F7FA'; ink='#203044'; muted='#64748B'; blue='#286CDD'; teal='#138F8D'; line='#A9B5C4'; dark='#34475C'
steel='#BAC9D8'; pale='#E1E7EE'
CAMS = [('FL', cam(TUBE_FRONT_MOUNT, BRACKET['F'], 1), blue), ('FR', cam(TUBE_FRONT_MOUNT, BRACKET['F'], -1), blue),
        ('RL', cam(TUBE_REAR_MOUNT, BRACKET['R'], 1), teal), ('RR', cam(TUBE_REAR_MOUNT, BRACKET['R'], -1), teal)]

fig = plt.figure(figsize=(15, 10.6), facecolor=bg)
fig.text(.055,.955,'CHARIOT',fontsize=11,weight='bold',color=blue)
fig.text(.055,.914,'Camera mount translations from base_link',fontsize=25,weight='bold',color=ink)
fig.text(.055,.884,'Origin: middle of the rear axle  ·  X forward, Y left, Z up  ·  Metres  ·  Measured from photos of the real chair',fontsize=12,color=muted)
ax = fig.add_axes([.045,.235,.42,.60]); side = fig.add_axes([.485,.235,.48,.60])
for a in (ax, side):
    a.set_aspect('equal'); a.set_facecolor(bg); a.axis('off')
ax.set_xlim(-.62,.62); ax.set_ylim(-.33,.96)
side.set_xlim(-.37,1.05); side.set_ylim(-.13,1.10)
fig.text(.055,.842,'PLAN  (X, Y)',fontsize=13,weight='bold',color=ink)
fig.text(.50,.842,'SIDE  (X, Z)',fontsize=13,weight='bold',color=ink)

def dim(a, p, q, label, off=(0,0), ha='center', va='center', fs=10, color=ink):
    a.annotate('',q,p,arrowprops=dict(arrowstyle='<->',color=color if color!=ink else muted,lw=1.1,shrinkA=0,shrinkB=0),zorder=15)
    a.text((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1],label,ha=ha,va=va,color=color,fontsize=fs,bbox=dict(fc=bg,ec='none',pad=1.6),zorder=16)
def rbox(a,x,y,w,h,r,fc,z,lw=1.3,ec=dark):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',fc=fc,ec=ec,lw=lw,zorder=z))
def ext(a,xs,ys,c=muted):
    a.plot(xs,ys,c=c,lw=.8,ls=(0,(3,3)),zorder=11)

# ---------------- plan: screen u = -Y, v = X ----------------
ax.plot([-.27,.27],[.56,.56],c=dark,lw=3,zorder=3)
rbox(ax,-.143,.737,.286,.111,.02,'#CFD8E3',5)                         # footrest
for s in (-1,1):
    ax.plot([s*.09,s*.09],[.46,.75],c=dark,lw=3,zorder=4)
    ax.plot([s*.235,s*.255,s*.28],[0,.49,SWIVEL_X],c=dark,lw=6,zorder=4,solid_capstyle='round')  # swing arm
    rbox(ax,s*TRACK/2-TYRE_W/2,-R_REAR,TYRE_W,2*R_REAR,.02,dark,6,1,ink)
    rbox(ax,s*SWIVEL_Y-.0225,SWIVEL_X-TRAIL-R_CAST,.045,2*R_CAST,.015,dark,6,1,ink)
    ax.add_patch(Circle((s*SWIVEL_Y,SWIVEL_X),.016,fc=steel,ec=ink,lw=1,zorder=7))
    rbox(ax,s*.29-.03,.129,.06,.29,.022,'#F0F3F8',8,1.4)              # armrest pad
    ax.plot([s*.21,s*.29,s*.29],[.057,.057,.13],c=dark,lw=3,zorder=7)
    ax.add_patch(Circle((s*.208,-.005),.010,fc=steel,ec=ink,lw=1,zorder=9))
rbox(ax,-.21,.093,.42,.387,.03,steel,5)                               # seat
rbox(ax,-.20,0,.40,.06,.015,'#70879C',6)                              # backrest
rbox(ax,-.205,-.048,.41,.033,.016,dark,7,1,ink)                       # push bar
rbox(ax,.275,.47,.09,.18,.035,'#70879C',8)                           # joystick (right)
ax.text(.375,.565,'joystick',fontsize=9,color=muted,ha='left',va='center')
ax.plot([-TRACK/2,TRACK/2],[0,0],c=ink,ls='--',lw=1.2,zorder=10)
ax.plot([0,0],[-.2,.72],c=muted,ls=(0,(8,3,2,3)),lw=.8,zorder=9)
for n,(x,y,z),c in CAMS:
    u=-y; s=1 if u>0 else -1
    ax.annotate('',(u,x),(0,0),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.7,shrinkA=3,shrinkB=6),zorder=11)
    ax.add_patch(Rectangle((u-.016,x-.016),.032,.032,fc=c,ec='white',lw=1.2,zorder=14))
    if n[0]=='F': pos,va=(s*.375,x+(.0 if s<0 else -.055)),'center'
    else: pos,va=(s*.375,x-.0),'center'
    ax.text(*pos,f'{n}\nX {x:+.3f}\nY {y:+.3f}',ha='right' if s<0 else 'left',va=va,fontsize=10.5,color=c,weight='bold',zorder=16)
ax.scatter([0],[0],s=48,c='white',edgecolors=ink,linewidths=2,zorder=17)
ax.text(0,-.085,'base_link  (0, 0, 0)',ha='center',va='center',fontsize=10,color=ink,weight='bold',zorder=17,bbox=dict(fc=bg,ec='none',pad=1.6))
yf,yr=TUBE_FRONT_MOUNT[1],TUBE_REAR_MOUNT[1]
dim(ax,(-TRACK/2,-.215),(TRACK/2,-.215),f'{TRACK:.3f} rear track',(0,0))
ext(ax,[-TRACK/2]*2,[-.165,-.23]); ext(ax,[TRACK/2]*2,[-.165,-.23])
ax.plot([-.32,-.32],[-.27,-.29],c=muted,lw=.8); ax.plot([.32,.32],[-.27,-.29],c=muted,lw=.8)
dim(ax,(-.32,-.28),(.32,-.28),'0.640 overall width (spec)',(0,0))
ax.annotate('X',(0,.955),(0,.87),ha='center',va='center',fontsize=11,weight='bold',color=ink,arrowprops=dict(arrowstyle='-|>',color=ink,lw=1.5))
ax.annotate('Y',(-.55,-.28),(-.45,-.28),ha='center',va='center',fontsize=11,weight='bold',color=ink,arrowprops=dict(arrowstyle='-|>',color=ink,lw=1.5))

# ---------------- side: h = height above floor ----------------
z0=R_REAR
side.plot([-.33,.98],[0,0],c=line,lw=1.4)
for x,r in ((0,R_REAR),(SWIVEL_X-TRAIL,R_CAST)):
    side.add_patch(Circle((x,r),r,fc=dark,ec=ink,lw=1.3,zorder=4))
    side.add_patch(Circle((x,r),r*.64,fc='#91A3B5',ec=bg,lw=1.1,zorder=5))
side.plot([SWIVEL_X,SWIVEL_X-.01,SWIVEL_X-TRAIL],[.235,.205,R_CAST],c=dark,lw=4,zorder=6,solid_capstyle='round')
rbox(side,SWIVEL_X-.018,.225,.036,.061,.006,steel,7)
side.plot([.02,.49],[.17,.385],c=dark,lw=9,zorder=6,solid_capstyle='round')
side.plot([.02,.49],[.17,.385],c=steel,lw=6,zorder=6,solid_capstyle='round')
side.plot([.49,.56,.623],[.385,.37,.311],c=dark,lw=9,zorder=6,solid_capstyle='round')
side.plot([.49,.56,.623],[.385,.37,.311],c=steel,lw=6,zorder=6,solid_capstyle='round')
side.add_patch(Circle((.49,.385),.040,fc=dark,ec=ink,zorder=8)); side.add_patch(Circle((.49,.385),.030,fc='none',ec=pale,lw=1.2,zorder=9))
side.add_patch(Circle((.623,.311),.023,fc=dark,ec=ink,zorder=8))
side.plot([.17,.593],[.276,.291],c=dark,lw=3,zorder=3); side.plot([.593,.56,.60,.737],[.291,.20,.165,.145],c=dark,lw=3,zorder=3)
side.add_patch(Polygon([(.848,.169),(.737,.140),(.737,.158),(.843,.186)],fc=dark,ec=ink,zorder=7))
side.add_patch(FancyBboxPatch((.093,.440),.385,.075,boxstyle='round,pad=0,rounding_size=.022',fc='#70879C',ec=dark,lw=1.4,zorder=7))
back=[(.150,.265),(.078,.497),(.045,.645),(-.003,.850),(-.020,.915)]
side.plot(*zip(*back),c=dark,lw=5.5,zorder=5,solid_capstyle='round')
side.add_patch(Polygon([(.050,.640),(.0,.846),(.028,.852),(.079,.646)],fc=steel,ec=dark,lw=1,zorder=6))
side.plot([-.009,-.032],[.876,.943],c=ink,lw=11,zorder=7,solid_capstyle='round')
arm=[(.057,.611),(.10,.648),(.135,.666),(.25,.685),(.375,.700),(.405,.690),(.421,.670),(.424,.655),(.417,.632),(.400,.614),(.369,.602)]
side.plot(*zip(*arm),c=dark,lw=6.5,zorder=9,solid_capstyle='round',solid_joinstyle='round')
side.plot(*zip(*arm),c='#D7DFE8',lw=4,zorder=9,solid_capstyle='round',solid_joinstyle='round')
side.add_patch(Polygon([(.129,.674),(.129,.694),(.376,.734),(.408,.728),(.419,.715),(.40,.704),(.25,.692)],fc=dark,ec=ink,zorder=10))
side.plot([.299,.147],[.636,.443],c=dark,lw=4,zorder=8,solid_capstyle='round')
side.add_patch(Polygon([(.312,.688),(.312,.645),(.299,.628),(.283,.645),(.201,.648),(.205,.676)],fc='#91A3B5',ec=dark,zorder=8))
for p in ((.057,.611),(.147,.443)): side.add_patch(Circle(p,.012,fc=ink,ec=ink,zorder=11))
for (n,(x,y,z),c),lab in ((CAMS[0],'FL / FR'),(CAMS[2],'RL / RR')):
    h=z+z0
    side.annotate('',(x,h),(0,z0),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.7,shrinkA=3,shrinkB=6),zorder=12)
    side.add_patch(Rectangle((x-.017,h-.017),.034,.034,fc=c,ec='white',lw=1.2,zorder=14))
    if n=='FL':
        side.text(x+.035,h+.012,f'{lab}\nX {x:+.3f}\nZ {z:+.3f}',color=c,fontsize=10.5,weight='bold',va='bottom',zorder=16)
        ext(side,[x+.02,.70],[h,h],c); dim(side,(.68,z0),(.68,h),f'{z:.3f}',(0,.0),color=c)
    else:
        side.text(x+.095,h-.005,f'{lab}\nX {x:+.3f}\nZ {z:+.3f}',color=c,fontsize=10.5,weight='bold',va='center',zorder=16)
        ext(side,[-.23,x-.02],[h,h],c); dim(side,(-.21,z0),(-.21,h),f'{z:.3f}',(0,0),color=c)
ext(side,[-.23,-.02],[z0,z0]); ext(side,[.02,.90],[z0,z0])
side.scatter([0],[z0],s=48,c='white',edgecolors=ink,linewidths=2,zorder=17)
side.text(-.175,z0-.045,'base_link',fontsize=10,weight='bold',color=ink,ha='right',va='center')
dim(side,(.90,0),(.90,z0),'0.159\naxle height',(-.012,-.005),ha='right',fs=9.5)
dim(side,(.98,0),(.98,.960),'0.960',(0,.06),fs=10); ext(side,[-.02,.99],[.960,.960])
dim(side,(0,-.045),(SWIVEL_X,-.045),f'{SWIVEL_X:.3f}  axle to caster swivel')
ext(side,[0,0],[z0,-.055]); ext(side,[SWIVEL_X]*2,[.225,-.055])
dim(side,(-R_REAR,-.105),(.848,-.105),'≈1.01 overall length')
ext(side,[-R_REAR]*2,[.14,-.115]); ext(side,[.848]*2,[.165,-.115])

# ---------------- translation table ----------------
cols=[.055,.115,.40,.50,.60,.70]
heads=['Camera','Mount point','X','Y','Z','Height above floor']
yy=.196
for cx,t in zip(cols,heads): fig.text(cx,yy,t,fontsize=10.5,color=muted,ha='left')
fig.add_artist(plt.Line2D([.055,.945],[yy-.009]*2,color=line,lw=1))
where={'F':'Front of armrest loop','R':'Back tube, just below handle foam'}
for i,(n,(x,y,z),c) in enumerate(CAMS):
    y0=yy-.030-i*.023
    for cx,t,k in zip(cols,[n,('Left' if y>0 else 'Right')+' · '+where[n[0]],f'{x:+.3f}',f'{y:+.3f}',f'{z:+.3f}',f'{z+z0:.3f}'],range(6)):
        fig.text(cx,y0,t,fontsize=11.5,color=c if k==0 else ink,weight='bold' if k in(0,2,3,4) else 'normal',ha='left')
fig.text(.055,.055,'Points are tube centrelines. Camera bracket offset is not included.  Estimated accuracy: X ±0.02 m, Y and Z ±0.01 m.',color=ink,fontsize=10.5)
fig.text(.055,.032,'Left/right symmetry assumed. Wheel diameters (317.5 / 203.2 mm) and overall width are spec values. Frame outline is simplified. Not a calibration.',color=muted,fontsize=10)
fig.savefig(Path(__file__).with_name('chariot-geometry.png'),facecolor=bg,dpi=150)
