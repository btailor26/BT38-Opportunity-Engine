"""Offline Blender insert rig. Pinch → enter → release → withdraw.
Usage: blender -b -t 7 --python build.py -- /absolute/output [proof|render].
"""
import bpy, math, sys, json, os
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi
D=Path(sys.argv[sys.argv.index('--')+1]); mode=sys.argv[-1]
D.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def V(a):return Vector(a)
def mix(a,b,t):return a*(1-t)+b*t
def smooth(q):
 q=min(1,max(0,q));return q*q*(3-2*q)
def sample(t,keys):
 for (a,p),(b,q) in zip(keys,keys[1:]):
  if t<=b:return mix(p,q,smooth((t-a)/(b-a)))
 return keys[-1][1]
def material(n,c,rough=.44,metal=0,texture=None):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if texture:
  no=m.node_tree.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=texture[0];no.inputs['Detail'].default_value=2.1
  b=m.node_tree.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=texture[1];b.inputs['Distance'].default_value=.022
  m.node_tree.links.new(no.outputs['Fac'],b.inputs['Height']);m.node_tree.links.new(b.outputs['Normal'],p.inputs['Normal'])
 return m
skin=material('Fair warm skin',(.55,.25,.151),.44,texture=(35,.10)); skin.node_tree.nodes.get('Principled BSDF').inputs['Subsurface Weight'].default_value=.065
nail=material('Natural matte nail',(.61,.327,.261),.40)
cream=material('Cream wool knit',(.78,.62,.44),.76,texture=(65,.64))
paper=material('Forest green paper',(.032,.105,.066),.57,texture=(46,.42))
kraft=material('Unbleached kraft inner rim',(.41,.239,.122),.87,texture=(43,.27))
dark=material('Kraft inner cap',(.10,.050,.022),.94)
inside=material('Inner brown cardboard',(.26,.137,.061),.91,texture=(45,.23))
brass=material('Brushed brass',(.81,.42,.084),.23,.77,texture=(83,.12))
red=material('Crimson ribbon',(.38,.019,.038),.46,texture=(80,.36))
motif=material('Cream printed stars',(.84,.71,.46),.62)
def add(o,m):
 o.data.materials.append(m);return o
def uv(n,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1);o=bpy.context.object;o.name=n;add(o,m)
 for q in o.data.polygons:q.use_smooth=True
 return o
def mesh(name,vs,fs,materials):
 d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update()
 o=bpy.data.objects.new(name,d);S.collection.objects.link(o)
 for m in materials:add(o,m)
 return o
def curve(name,pts,r,m):
 d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=12;d.bevel_depth=r;d.bevel_resolution=3
 z=d.splines.new('BEZIER');z.bezier_points.add(len(pts)-1)
 for a,p in zip(z.bezier_points,pts):a.co=p;a.handle_left_type='AUTO';a.handle_right_type='AUTO'
 o=bpy.data.objects.new(name,d);S.collection.objects.link(o);add(o,m);return o
axis=V((.957,0,.29)).normalized()
up=V((-.29,0,.957)).normalized()
side=V((0,1,0))
rim=V((.48,.01,.53))
def local(x,y,z):return rim+axis*x+side*y+up*z
def tube():
 n=56;r=.29;ri=.257;L=1.89
 rings=[(0,r),(-L,r),(-L,ri),(-.012,ri)]
 vs=[local(x,rr*cos(2*pi*i/n),rr*sin(2*pi*i/n)) for x,rr in rings for i in range(n)]
 fs=[(j*n+i,j*n+(i+1)%n,((j+1)%4)*n+(i+1)%n,((j+1)%4)*n+i) for j in range(4) for i in range(n)]
 o=mesh('Hollow paper cracker with real opening',vs,fs,[paper,kraft,inside])
 for i,f in enumerate(o.data.polygons):f.material_index=0 if i<n else (2 if 2*n<=i<3*n else 1);f.use_smooth=True
 # Interior stopper, separate from the opening.
 v=[local(-1.74,ri*cos(2*pi*i/n),ri*sin(2*pi*i/n)) for i in range(n)]
 mesh('Internal kraft backstop',v,[tuple(range(n))],[dark])
 # Printed stars on the paper, not floating.
 def on_shell(x,theta):return local(x,.291*cos(theta),.291*sin(theta))
 for j in range(7):
  for k in range(7):
   xc=-.14-j*.22; th=(k+.46*(j%2))*2*pi/7
   vs=[on_shell(xc+(.054 if i%2==0 else .023)*cos(i*pi/5),th+(.054 if i%2==0 else .023)*sin(i*pi/5)/.29) for i in range(10)]
   mesh('Ivory print',vs,[tuple(range(10))],[motif])
tube()
def shaped_end():
 n=40
 rings=[(-1.83,.276),(-1.94,.13),(-2.10,.105),(-2.29,.206),(-2.43,.247)]
 v=[];f=[]
 for j,(x,r) in enumerate(rings):
  for i in range(n):
   q=2*pi*i/n;rr=r*(1+(.018 if j<2 else .085)*cos(8*q))
   v.append(local(x,rr*cos(q),rr*sin(q)))
 for j in range(len(rings)-1):
  for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
 o=mesh('Folded cracker paper end',v,f,[paper])
 for p in o.data.polygons:p.use_smooth=True
 x=-2.07;rr=.117
 vs=[local(x+dx,rr*cos(2*pi*i/n),rr*sin(2*pi*i/n)) for dx in [-.048,.048] for i in range(n)]
 fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
 mesh('Red ribbon wrap',vs,fs,[red])
 for sg in [-1,1]:
  curve('Knot loop', [local(x,0,.106),local(x-.12,sg*.18,.238),local(x-.25,sg*.12,.245),local(x-.05,sg*.015,.12)],.028,red)
  curve('Ribbon tail',[local(x,0,.113),local(x+.12,sg*.15,.06),local(x+.22,sg*.21,-.058)],.026,red)
shaped_end()
# Star in its own local coordinate frame. Ten rim vertices, with two raised faceted centres.
def make_star():
 v=[(0,(.182 if i%2==0 else .086)*sin(i*pi/5),(.182 if i%2==0 else .086)*cos(i*pi/5)) for i in range(10)]
 v +=[(.037,0,0),(-.026,0,0)]
 fs=[(10,i,(i+1)%10) for i in range(10)]+[(11,(i+1)%10,i) for i in range(10)]
 return mesh('Brass five-point ornament',v,fs,[brass])
star=make_star()
bpy.ops.mesh.primitive_torus_add(major_segments=28,minor_segments=10,major_radius=.029,minor_radius=.008)
loop=bpy.context.object;loop.name='Solid brass hanging eye';add(loop,brass);loop.rotation_euler=(0,pi/2,0)
loop.parent=star;loop.location=(0,0,.205)
R=__import__('mathutils').Matrix((axis,side,up)).transposed()
star.rotation_mode='QUATERNION';star.rotation_quaternion=R.to_quaternion()
# Warm, visible natural contact shadows from area lights on the wood.
wood=material('Honey oak worktop',(.31,.119,.044),.52)
nodes=wood.node_tree.nodes;links=wood.node_tree.links;p=nodes.get('Principled BSDF')
co=nodes.new('ShaderNodeTexCoord');vec=nodes.new('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=(.24,12,1)
noi=nodes.new('ShaderNodeTexNoise');noi.inputs['Scale'].default_value=3.4;noi.inputs['Detail'].default_value=3
r=nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.20;r.color_ramp.elements[0].color=(.105,.032,.012,1);r.color_ramp.elements[1].position=.86;r.color_ramp.elements[1].color=(.47,.209,.069,1)
links.new(co.outputs['Object'],vec.inputs[0]);links.new(vec.outputs[0],noi.inputs['Vector']);links.new(noi.outputs['Fac'],r.inputs[0]);links.new(r.outputs[0],p.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.415));add(bpy.context.object,wood)
# A covered low wooden riser supports the tail and prevents the tube floating.
bpy.ops.mesh.primitive_cube_add(size=1,location=(-.98,.01,-.365))
base=bpy.context.object;base.name='Oak craft support';base.scale=(.51,.69,.22);add(base,wood)
bv=base.modifiers.new('Rounded rim','BEVEL');bv.width=.085;bv.segments=4
def lamp(n,loc,energy,col,size,target):
 d=bpy.data.lights.new(n,'AREA');d.energy=energy;d.color=col;d.shape='DISK';d.size=size
 o=bpy.data.objects.new(n,d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
lamp('Soft window key',(-2,-3,5),510,(1,.91,.79),4.2,(0,0,.4))
lamp('Warm bounce',(3,2,4),220,(1,.76,.54),3.5,(0,0,.6))
lamp('Screen-side soft fill',(4,-2,2.2),83,(.78,.87,1),3.1,(0,0,.5))
W=bpy.data.worlds.new('Diffuse room');S.world=W;W.use_nodes=True;W.node_tree.nodes.get('Background').inputs[0].default_value=(.36,.30,.23,1);W.node_tree.nodes.get('Background').inputs[1].default_value=.35
# A left supporting hand is intentionally kept just out of frame; this insert needs only the right hand.
# Each joint chain is rendered as tapered overlapping meshes with independently changing joint positions.
palm=uv('Palm',skin);wrist=uv('Wrist',skin);sleeve=uv('Fair Isle cream sleeve cuff',cream)
forearm=uv('Cream sweater sleeve extends to arm',cream)
names=['thumb','index','middle','ring','little']
fingers={n:[uv(n+' phalanx '+str(j),skin) for j in range(3)] for n in names}
knots={n:[uv(n+' joint '+str(j),skin) for j in range(2)] for n in names}
tips={n:uv(n+' nail',nail) for n in names}
def sph(o,p,scale,q=None):
 o.location=p;o.scale=scale;o.rotation_mode='QUATERNION';o.rotation_quaternion=q or __import__('mathutils').Quaternion()
def seg(o,a,b,r1,r2):
 d=b-a; sph(o,(a+b)*.5,(r1,r2,d.length*.65),d.to_track_quat('Z','Y'))
def set_pose(t):
 # The contact frame for the wrist follows the same world-space target as the gift until release.
 # The geometry of the star is fully inside the rim before the finger pads separate.
 apo=[(0,V((.74,-.13,.39))),(1.24,V((.34,-.055,.215))),(2.30,V((.038,0,.025))),(2.83,V((-.245,0,.045))),(3.00,V((-.25,0,.04))),(3.38,V((.015,-.02,.143))),(4.65,V((.94,-.13,.55))),(5,V((1.0,-.13,.57)))]
 a=sample(t,apo); pinch=local(a.x,a.y,a.z)+up*.216
 reveal=smooth((t-2.88)/.24)
 if t<2.96: star.location=local(a.x,a.y,a.z)
 else:
  drop=smooth((t-2.96)/.40);star.location=local(-.25-.31*drop,0,.045-.128*drop)
 # Rounded cuff and articulated palm travel as a single supported limb.
 root=pinch+V((.49,.065,.34))
 # Constant world-space skin thickness and short, restrained wrist rotation.
 q=V((.82,.12,.53)).to_track_quat('Z','Y')
 sph(palm,root+V((-.09,.012,-.052)),(.204,.111,.258),q)
 sph(wrist,root+V((.20,.022,.132)),(.123,.098,.211),q)
 sph(sleeve,root+V((.37,.034,.24)),(.159,.149,.238),q)
 seg(forearm,root+V((.36,.037,.23)),root+V((2.30,.315,1.26)),.198,.186)
 idx=pinch+V((.008,-.044-.12*reveal,.008+.021*reveal))
 thu=pinch+V((-.018,.040+.128*reveal,-.002-.019*reveal))
 F={
  'index':[root+V((-.15,-.10,-.056)),pinch+V((.237,-.113,.154)),pinch+V((.097,-.091-.035*reveal,.070)),idx],
  'thumb':[root+V((-.04,.11,-.117)),pinch+V((.218,.176,.118)),pinch+V((.094,.108+.033*reveal,.032)),thu],
 }
 for j,n in enumerate(['middle','ring','little']):
  F[n]=[root+V((-.17,-.026+j*.072,-.055)),root+V((-.37,-.025+j*.067,-.093)),root+V((-.41,-.013+j*.063,-.205+(.022*j))),root+V((-.32,.003+j*.056,-.252+(.026*j)))]
 for n,ps in F.items():
  m=1 if n!='little' else .81;m*=1.12 if n=='thumb' else 1
  for j,o in enumerate(fingers[n]):seg(o,ps[j],ps[j+1],(.063-j*.008)*m,(.054-j*.006)*m)
  for j,o in enumerate(knots[n]):sph(o,ps[j+1],((.057-j*.008)*m,)*3)
  if n in ['thumb','index']:
   end=ps[-1];dv=(end-ps[-2]).normalized();ql=dv.to_track_quat('Z','Y');off=V((.012,-.028 if n=='index' else .024,.019))
   sph(tips[n],end-dv*.023+off,(.027,.014,.032),ql)
  else:
   end=ps[-1];sph(tips[n],end+V((.012,-.005,.017)),(.024,.012,.027))
camd=bpy.data.cameras.new('Locked table macro')
cam=bpy.data.objects.new('Locked table macro',camd);S.collection.objects.link(cam);S.camera=cam
cam.location=(4.1,-5.5,4.10);target=V((.10,0,.697));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
camd.type='ORTHO';camd.ortho_scale=4.02
S.render.engine='CYCLES';S.cycles.samples=7 if mode=='render' else 16;S.cycles.use_denoising=False;S.cycles.max_bounces=3
S.render.resolution_x=432;S.render.resolution_y=768;S.render.resolution_percentage=100
S.render.fps=30;S.frame_start=0;S.frame_end=149
S.view_settings.view_transform='AgX'
def update(scene,_=None):set_pose(scene.frame_current/30)
bpy.app.handlers.frame_change_post.append(update)
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=88
if mode=='proof':
 for f in [2,37,73,84,95,128]:
  S.frame_set(f);S.render.filepath=str(D/f'proof-{f:03d}.jpg');bpy.ops.render.render(write_still=True)
else:
 S.render.filepath=str(D/'f-');bpy.ops.render.render(animation=True)
