import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Wedge
import numpy as np
from pathlib import Path
from matplotlib.lines import Line2D

bg='#F5F7FA'; ink='#203044'; muted='#64748B'; blue='#286CDD'; teal='#138F8D'; line='#A9B5C4'; dark='#34475C'
fig=plt.figure(figsize=(15,8.6),dpi=140,facecolor=bg)
gs=fig.add_gridspec(1,2,left=.055,right=.965,top=.755,bottom=.15,wspace=.10,width_ratios=[1.11,1])
ax=fig.add_subplot(gs[0]); side=fig.add_subplot(gs[1])
fig.text(.055,.945,'CHARIOT',fontsize=11,weight='bold',color=blue)
fig.text(.055,.892,'Wheelchair geometry & four-camera rig',fontsize=25,weight='bold',color=ink)
fig.text(.055,.849,'Rear-axle reference frame  ·  Metres  ·  Nominal chassis and estimated mounting coordinates',fontsize=12,color=muted)
for a in (ax,side):
    a.set_aspect('equal')
    a.set_facecolor(bg)
    a.axis('off')
ax.set_xlim(-1.06,1.06); ax.set_ylim(-.86,1.19)
side.set_xlim(-.38,1.0); side.set_ylim(-.14,1.13)
ax.set_title('PLAN / HORIZONTAL FOV',loc='left',fontsize=13,weight='bold',color=ink,pad=14)
side.set_title('SIDE / OPTICAL-CENTRE HEIGHT',loc='left',fontsize=13,weight='bold',color=ink,pad=14)
# screen plan u = -Y, v = X
cams=[('FL',.36,.28,.591,25,blue),('FR',.36,-.28,.591,-25,blue),('RL',.05,.24,.791,140,teal),('RR',.05,-.24,.791,-140,teal)]
for name,x,y,z,yaw,col in cams:
    u,v=-y,x
    ang=90+yaw
    ax.add_patch(Wedge((u,v),.75,ang-67.5,ang+67.5,fc=col,ec=col,lw=1.1,alpha=.12,zorder=1))
    # optical axes (dashed)
    dx,dy=.63*np.cos(np.deg2rad(ang)),.63*np.sin(np.deg2rad(ang))
    ax.annotate('',(u+dx,v+dy),(u,v),arrowprops=dict(arrowstyle='-|>',lw=1.5,color=col,linestyle='--'),zorder=2)
# outline extent
ax.add_patch(Rectangle((-.32,-.20),.64,1,fill=False,ec=muted,lw=1,ls=(0,(4,4)),zorder=3))
# chassis frame, seat, footrest, back
ax.add_patch(FancyBboxPatch((-.216,.015),.432,.61,boxstyle='round,pad=0.01,rounding_size=0.065',fc='#E1E7EE',ec=dark,lw=1.9,zorder=4))
ax.add_patch(FancyBboxPatch((-.23,.035),.46,.46,boxstyle='round,pad=0,rounding_size=0.035',fc='#BAC9D8',ec=dark,lw=1.3,zorder=5))
ax.add_patch(FancyBboxPatch((-.23,.0),.46,.045,boxstyle='round,pad=0,rounding_size=0.012',fc=dark,ec=dark,zorder=6))
ax.add_patch(FancyBboxPatch((-.18,.66),.36,.14,boxstyle='round,pad=0,rounding_size=0.025',fc='#CFD8E3',ec=dark,lw=1.35,zorder=5))
for sign in [-1,1]:
    # wheel width is illustrative, tyre length from nominal diameter
    u=sign*.270
    ax.add_patch(FancyBboxPatch((u-.04,-.3175/2),.08,.3175,boxstyle='round,pad=0,rounding_size=.025',fc=dark,ec=ink,lw=1,zorder=7))
    u=sign*.240
    ax.add_patch(FancyBboxPatch((u-.035,.54-.2032/2),.07,.2032,boxstyle='round,pad=0,rounding_size=.021',fc=dark,ec=ink,lw=1,zorder=7))
    # schematic armrest loops
    ax.add_patch(FancyBboxPatch((sign*.26-.022,.20),.044,.32,boxstyle='round,pad=0,rounding_size=.02',fc='#F0F3F8',ec=dark,lw=1.5,zorder=6))
# rear axle & origin
ax.plot([-.27,.27],[0,0],c=ink,ls='--',lw=1.2,zorder=8)
ax.scatter([0],[0],s=22,c=ink,zorder=9)
ax.text(0,-.045,'base_link',ha='center',va='top',color=ink,fontsize=9,zorder=10,bbox=dict(facecolor=bg,edgecolor='none',pad=1.4))
for name,x,y,z,yaw,col in cams:
    u,v=-y,x
    ax.add_patch(Rectangle((u-.020,v-.020),.04,.04,fc=col,ec='white',lw=1.2,zorder=12))
    left=u<0
    ax.annotate(f'{name}  {yaw:+d}°',(u,v),xytext=(-9 if left else 9,8 if name.startswith('F') else -13),textcoords='offset points',ha='right' if left else 'left',va='bottom' if name.startswith('F') else 'top',fontsize=10,color=col,weight='bold',bbox=dict(facecolor=bg,edgecolor='none',pad=1.7),zorder=13)
# dimension width, wheel base
def dim(a,p,q,label,offset=(0,0),ha='center',va='center',fs=10):
    a.annotate('',q,p,arrowprops=dict(arrowstyle='<->',color=muted,lw=1,shrinkA=0,shrinkB=0),zorder=15)
    c=((p[0]+q[0])/2+offset[0],(p[1]+q[1])/2+offset[1])
    a.text(*c,label,ha=ha,va=va,color=ink,fontsize=fs,bbox=dict(facecolor=bg,edgecolor='none',pad=2),zorder=16)
dim(ax,(-.32,-.25),(.32,-.25),'0.640 m width',(0,-.05))
dim(ax,(.36,0),(.36,.54),'0.540 m\nwheelbase',(.065,0),ha='left')
ax.plot([.32,.36],[0,0],c=muted,lw=.8); ax.plot([.32,.36],[.54,.54],c=muted,lw=.8)
ax.annotate('X  forward',(0,1.12),(0,.91),ha='center',va='bottom',fontsize=10,color=ink,arrowprops=dict(arrowstyle='-|>',color=ink,lw=1.5))
ax.annotate('Y  left',(-.98,-.65),(-.66,-.65),ha='left',va='center',fontsize=10,color=ink,arrowprops=dict(arrowstyle='-|>',color=ink,lw=1.5))
# side elevation: x increases to right, z height ground
z0=.15875
side.plot([-.28,.92],[0,0],c=line,lw=1.25)
side.add_patch(Rectangle((-.2,0),1,.96,ec=muted,fc='none',ls=(0,(4,4)),lw=1))
# nominal wheel circles
for x,r,label in [(0,.15875,'Ø317.5 mm'),(.54,.1016,'Ø203.2 mm')]:
    side.add_patch(Circle((x,r),r,fc=dark,ec=ink,lw=1.3,zorder=4))
    side.add_patch(Circle((x,r),r*.62,fc='#91A3B5',ec=bg,lw=1.1,zorder=5))
    side.add_patch(Circle((x,r),r*.13,fc=ink,ec='none',zorder=6))
    side.text(x,-.035,label,fontsize=9.5,ha='center',color=muted)
# side schematic chassis
side.plot([0,.25,.54],[.16,.33,.10],c=dark,lw=4,zorder=3,solid_capstyle='round')
side.plot([.055,.35,.55],[.29,.29,.12],c=dark,lw=3,zorder=3)
side.add_patch(FancyBboxPatch((.03,.47),.46,.045,boxstyle='round,pad=0,rounding_size=.018',fc='#70879C',ec=dark,lw=1.5,zorder=6))
side.plot([.06,.05,.05],[.31,.76,.96],c=dark,lw=4,zorder=3,solid_capstyle='round')
side.add_patch(FancyBboxPatch((.035,.52),.057,.365,boxstyle='round,pad=0,rounding_size=.015',fc='#BAC9D8',ec=dark,lw=1,zorder=5))
side.plot([.07,.43,.45,.43,.12],[.70,.70,.65,.60,.60],c=dark,lw=3.0,zorder=5,solid_capstyle='round')
side.plot([.49,.62,.73],[.48,.10,.10],c=dark,lw=3)
side.add_patch(Rectangle((.65,.085),.15,.023,fc=dark,ec='none',zorder=5))
# camera elevation markers and height guides; each dot denotes symmetric pair
for name,x,y,z,yaw,col in [cams[0],cams[2]]:
    ground=z+z0
    side.add_patch(Rectangle((x-.017,ground-.017),.034,.034,fc=col,ec='white',lw=1.1,zorder=12))
    end=.86 if name=='FL' else -.25
    side.plot([x,end],[ground,ground],color=col,ls=(0,(3,3)),lw=1.0,zorder=2)
    if name=='FL':
        side.annotate('FL / FR\n0.750 m',(x,ground),(.57,.80),ha='left',va='bottom',color=col,fontsize=11,weight='bold',arrowprops=dict(arrowstyle='-',lw=1.1,color=col),zorder=13,bbox=dict(facecolor=bg,edgecolor='none',pad=2))
    else:
        side.annotate('RL / RR\n0.950 m',(x,ground),(-.18,1.035),ha='left',va='bottom',color=col,fontsize=11,weight='bold',arrowprops=dict(arrowstyle='-',lw=1.1,color=col),zorder=13,bbox=dict(facecolor=bg,edgecolor='none',pad=2))
# axle and height dimension
side.scatter([0],[z0],s=23,c='white',edgecolors=ink,zorder=10)
side.annotate('rear driven axle / origin',(0,z0),(-.29,.32),ha='left',fontsize=9.5,color=ink,arrowprops=dict(arrowstyle='-',color=muted,lw=1),bbox=dict(facecolor=bg,edgecolor='none',pad=2))
dim(side,(-.2,-.085),(.8,-.085),'1.000 m length',(0,-.041))
dim(side,(.9,0),(.9,.96),'0.960 m\nheight',(.015,0),ha='left',fs=9.5)
side.text(.45,.52,'seat ≈0.51 m',color=muted,fontsize=9,ha='left',va='bottom')
# footer
fig.text(.055,.105,'●  Front cameras: ±25° yaw',color=blue,weight='bold',fontsize=11)
fig.text(.32,.105,'●  Rear cameras: ±140° yaw',color=teal,weight='bold',fontsize=11)
fig.text(.59,.105,'Nominal horizontal FOV: 135° each  |  Pitch: −15°',color=ink,fontsize=11)
fig.text(.055,.058,'Reference geometry only. Wedges show nominal horizontal directions, not calibrated overlap or guaranteed coverage. Wheel widths and frame outlines schematic.',color=muted,fontsize=10)
fig.savefig(Path(__file__).with_name('chariot-geometry.png'),facecolor=bg,dpi=130)
