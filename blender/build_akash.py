import bpy, math, os
from mathutils import Vector
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT=os.path.join(ROOT,'output'); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(n,c):
 m=bpy.data.materials.new(n); m.diffuse_color=(*c,1); return m
skin=mat('Warm skin',(.55,.31,.21)); shirt=mat('Deep blue shirt',(.025,.07,.22)); jeans=mat('Blue jeans',(.035,.10,.28)); hair=mat('Black hair',(.012,.009,.015)); white=mat('White sneakers',(.9,.91,.93)); dark=mat('Dark details',(.025,.02,.025))
def ball(n,loc,scale,ma):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc); o=bpy.context.object; o.name=n; o.scale=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(ma)
 for p in o.data.polygons:p.use_smooth=True
 return o
ad=bpy.data.armatures.new('AkashHumanoid'); rig=bpy.data.objects.new('AKASH_RIG',ad); bpy.context.collection.objects.link(rig); bpy.context.view_layer.objects.active=rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
def bone(n,h,t,p=None):
 x=ad.edit_bones.new(n); x.head=h; x.tail=t
 if p:x.parent=ad.edit_bones[p]
bone('root',(0,0,0),(0,0,.15)); bone('pelvis',(0,0,.9),(0,0,1.1),'root'); bone('spine',(0,0,1.1),(0,0,1.48),'pelvis'); bone('chest',(0,0,1.48),(0,0,1.68),'spine'); bone('neck',(0,0,1.68),(0,0,1.82),'chest'); bone('head',(0,0,1.82),(0,0,2.15),'neck')
for s,v in [('L',1),('R',-1)]:
 bone('upper_arm.'+s,(v*.22,0,1.62),(v*.48,0,1.45),'chest'); bone('forearm.'+s,(v*.48,0,1.45),(v*.69,0,1.27),'upper_arm.'+s); bone('hand.'+s,(v*.69,0,1.27),(v*.79,0,1.24),'forearm.'+s)
 for i in range(4):
  x=v*(.75+i*.018); bone('finger%d.%s'%(i+1,s),(x,0,1.25),(x+v*.035,0,1.18),'hand.'+s)
 bone('thigh.'+s,(v*.12,0,1),(v*.12,0,.55),'pelvis'); bone('shin.'+s,(v*.12,0,.55),(v*.12,0,.12),'thigh.'+s); bone('foot.'+s,(v*.12,0,.12),(v*.12,-.2,.08),'shin.'+s)
bpy.ops.object.mode_set(mode='OBJECT'); rig.show_in_front=True
def attach(o,b):o.parent=rig; o.parent_type='BONE'; o.parent_bone=b
attach(ball('Torso',(0,0,1.42),(.29,.16,.36),shirt),'spine'); attach(ball('Chest',(0,0,1.62),(.33,.17,.2),shirt),'chest'); attach(ball('Neck',(0,0,1.77),(.1,.1,.13),skin),'neck'); attach(ball('Head',(0,-.01,2),(.23,.2,.28),skin),'head'); attach(ball('Hair',(0,.015,2.19),(.24,.22,.13),hair),'head')
for s,v in [('L',1),('R',-1)]:
 attach(ball('EyeWhite.'+s,(v*.08,-.19,2.03),(.05,.025,.034),white),'head'); attach(ball('Pupil.'+s,(v*.08,-.214,2.03),(.022,.012,.024),dark),'head'); attach(ball('Brow.'+s,(v*.08,-.195,2.09),(.06,.018,.016),hair),'head'); attach(ball('Sleeve.'+s,(v*.36,0,1.54),(.14,.13,.16),shirt),'upper_arm.'+s); attach(ball('Forearm.'+s,(v*.59,0,1.36),(.12,.11,.14),shirt),'forearm.'+s); attach(ball('Hand.'+s,(v*.75,0,1.24),(.07,.055,.065),skin),'hand.'+s); attach(ball('Thigh.'+s,(v*.12,0,.79),(.11,.13,.25),jeans),'thigh.'+s); attach(ball('Shin.'+s,(v*.12,0,.34),(.08,.10,.24),jeans),'shin.'+s); attach(ball('Shoe.'+s,(v*.12,-.08,.09),(.12,.21,.08),white),'foot.'+s)
def make_action(name,frames):
 bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='POSE')
 for p in rig.pose.bones:p.rotation_mode='XYZ'
 for frame,vals in frames:
  bpy.context.scene.frame_set(frame)
  for n,r in vals.items():
   p=rig.pose.bones.get(n)
   if p:p.rotation_euler=r; p.keyframe_insert(data_path='rotation_euler',frame=frame,group=n)
 bpy.ops.object.mode_set(mode='OBJECT')
 if rig.animation_data and rig.animation_data.action:rig.animation_data.action.name=name
make_action('Idle_Breathing',[(1,{'chest':(0,0,0)}),(12,{'chest':(-.025,0,0)}),(24,{'chest':(0,0,0)})])
make_action('Walk_Forward',[(1,{'thigh.L':(.45,0,0),'thigh.R':(-.45,0,0),'upper_arm.L':(-.3,0,0),'upper_arm.R':(.3,0,0)}),(13,{'thigh.L':(-.45,0,0),'thigh.R':(.45,0,0),'upper_arm.L':(.3,0,0),'upper_arm.R':(-.3,0,0)}),(25,{'thigh.L':(.45,0,0),'thigh.R':(-.45,0,0),'upper_arm.L':(-.3,0,0),'upper_arm.R':(.3,0,0)})])
make_action('Run',[(1,{'thigh.L':(.8,0,0),'thigh.R':(-.8,0,0)}),(9,{'thigh.L':(-.8,0,0),'thigh.R':(.8,0,0)}),(17,{'thigh.L':(.8,0,0),'thigh.R':(-.8,0,0)})])
make_action('Explain_Talking',[(1,{'upper_arm.R':(0,0,-.1)}),(12,{'upper_arm.R':(-.3,0,-.25),'forearm.R':(-.4,0,0)}),(24,{'upper_arm.R':(0,0,-.1)})])
make_action('Sit_Pose',[(1,{'thigh.L':(0,0,0),'thigh.R':(0,0,0)}),(12,{'thigh.L':(-1.1,0,0),'thigh.R':(-1.1,0,0),'spine':(.1,0,0)}),(24,{'thigh.L':(-1.1,0,0),'thigh.R':(-1.1,0,0),'spine':(.1,0,0)})])
make_action('Nod',[(1,{'head':(0,0,0)}),(8,{'head':(.16,0,0)}),(16,{'head':(-.1,0,0)}),(24,{'head':(0,0,0)})]); make_action('Shake_Head',[(1,{'head':(0,0,0)}),(8,{'head':(0,.22,0)}),(16,{'head':(0,-.22,0)}),(24,{'head':(0,0,0)})])

# Facial features: mouth cavity, teeth, tongue, and exportable phoneme shape keys
mouth=ball('Mouth_Cavity',(0,-.205,1.925),(.068,.022,.026),dark); attach(mouth,'head')
mouth.shape_key_add(name='Basis')
open_key=mouth.shape_key_add(name='A_Open')
for v in open_key.data:
 v.co.z *= 2.8
smile_key=mouth.shape_key_add(name='E_Smile')
for v in smile_key.data:
 v.co.x *= 1.12
 v.co.z *= .55
teeth=ball('Upper_Teeth',(0,-.229,1.94),(.045,.008,.009),white); attach(teeth,'head')
tongue_mat=mat('Tongue pink',(.65,.12,.18))
tongue=ball('Tongue',(0,-.231,1.908),(.028,.009,.009),tongue_mat); attach(tongue,'head')
# Eye highlights and ears
for s,v in [('L',1),('R',-1)]:
 attach(ball('EyeHighlight.'+s,(v*.073,-.229,2.045),(.009,.006,.01),white),'head')
 attach(ball('Ear.'+s,(v*.225,-.005,1.99),(.045,.07,.075),skin),'head')
# Animate a reusable talking mouth cycle
keys=mouth.data.shape_keys
keys.animation_data_create()
talk=keys.animation_data.action = bpy.data.actions.new('Face_Talk_Phoneme_Cycle')
for fr,val in [(1,0.0),(5,0.9),(9,0.15),(13,0.65),(17,0.0),(21,0.8),(25,0.0)]:
 open_key.value=val
 open_key.keyframe_insert(data_path='value',frame=fr,group='Mouth phonemes')

# Reusable stylized family-drama cast: separate named character groups
def cast_mat(name, color):
 return mat(name, color)
def cast_ball(name, loc, scale, material):
 return ball(name, loc, scale, material)
def cast_cylinder(name, a, b, radius, material):
 mid=(Vector(a)+Vector(b))*0.5
 bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=(Vector(b)-Vector(a)).length, location=mid)
 ob=bpy.context.object; ob.name=name; ob.data.materials.append(material)
 ob.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('Z','Y').to_euler()
 for p in ob.data.polygons:p.use_smooth=True
 return ob
def make_cast_person(role, x, gender, age, outfit, skin_color, hair_color, height=1.0):
 coll=bpy.data.collections.new('CAST_'+role.replace(' ','_')); bpy.context.scene.collection.children.link(coll)
 clothes=cast_mat(role+'_clothes',outfit); face=cast_mat(role+'_skin',skin_color); hairm=cast_mat(role+'_hair',hair_color)
 shoe=white
 z=height
 made=[]
 def keep(o):
  for cc in list(o.users_collection): cc.objects.unlink(o)
  coll.objects.link(o); made.append(o); return o
 # Head/body proportions vary gently by age and role; intentionally stylized, not photorealistic.
 keep(cast_ball(role+'_Torso',(x,0,1.02*z),(.22*z,.13*z,.30*z),clothes))
 keep(cast_ball(role+'_Head',(x,-.005,1.52*z),(.17*z,.15*z,.20*z),face))
 keep(cast_ball(role+'_Hair',(x,.012,1.68*z),(.18*z,.16*z,.09*z),hairm))
 for side in [-1,1]:
  keep(cast_ball(role+'_Eye',(x+side*.06*z,-.145*z,1.55*z),(.022*z,.012*z,.025*z),dark))
  keep(cast_cylinder(role+'_Arm',(x+side*.19*z,0,1.22*z),(x+side*.29*z,-.01,.78*z),.055*z,clothes))
  keep(cast_ball(role+'_Hand',(x+side*.29*z,-.01,.76*z),(.05*z,.05*z,.06*z),face))
  keep(cast_cylinder(role+'_Leg',(x+side*.09*z,0,.78*z),(x+side*.10*z,-.01,.18*z),.07*z,clothes))
  keep(cast_ball(role+'_Shoe',(x+side*.10*z,-.06,.10*z),(.09*z,.15*z,.05*z),shoe))
 # Adult women receive a simple shawl/scarf accent; older roles get a beard accent.
 if gender=='woman':
  scarf=cast_mat(role+'_scarf',(.65,.22,.32))
  keep(cast_ball(role+'_Scarf',(x,-.115*z,1.20*z),(.23*z,.035*z,.30*z),scarf))
 if age=='elder':
  keep(cast_ball(role+'_Beard',(x,-.14*z,1.40*z),(.09*z,.045*z,.10*z),hairm))
 # Collection root lets the complete character be moved together in Blender.
 root=bpy.data.objects.new(role+'_ROOT',None); coll.objects.link(root)
 for ob in made: ob.parent=root
 return root
cast_specs=[
 ('Mother',-3.2,'woman','elder',(.48,.12,.22),(.55,.31,.22),(.12,.08,.06),.92),
 ('Father',-2.6,'man','elder',(.22,.34,.48),(.55,.31,.22),(.035,.025,.02),1.02),
 ('Brother',-2.0,'man','adult',(.10,.25,.55),(.55,.31,.22),(.02,.015,.01),1.0),
 ('Sister',-1.4,'woman','adult',(.55,.16,.30),(.62,.38,.28),(.025,.015,.01),.96),
 ('Wife',-0.8,'woman','adult',(.28,.38,.62),(.58,.34,.24),(.02,.015,.01),.98),
 ('Child',-0.2,'man','child',(.95,.62,.08),(.62,.38,.28),(.025,.015,.01),.62),
 ('Uncle_Relative',.6,'man','elder',(.30,.38,.25),(.55,.31,.22),(.10,.08,.07),1.0),
 ('Aunt_Relative',1.2,'woman','elder',(.58,.30,.12),(.62,.38,.28),(.12,.08,.06),.90),
 ('Friend',1.8,'man','adult',(.12,.42,.42),(.55,.31,.22),(.02,.015,.01),1.0),
 ('Village_Elder',2.4,'man','elder',(.40,.32,.18),(.55,.31,.22),(.12,.08,.06),1.0),
 ('Chairman',3.0,'man','adult',(.20,.20,.28),(.55,.31,.22),(.02,.015,.01),1.04),
 ('Father_In_Law',3.6,'man','elder',(.32,.40,.55),(.55,.31,.22),(.10,.08,.06),1.0),
 ('Mother_In_Law',4.2,'woman','elder',(.52,.18,.28),(.62,.38,.28),(.12,.08,.06),.90),
 ('Doctor',4.8,'man','adult',(.88,.88,.90),(.55,.31,.22),(.02,.015,.01),1.02),
 ('Shopkeeper',5.4,'man','elder',(.18,.38,.26),(.55,.31,.22),(.12,.08,.06),.98)
]
for spec in cast_specs: make_cast_person(*spec)
# Simple reusable Bangladeshi story locations: floor pads and identifiable props.
def make_location(name, x, color):
 mc=cast_mat(name+'_ground',color)
 bpy.ops.mesh.primitive_plane_add(size=2.8, location=(x,1.2,-.02))
 p=bpy.context.object; p.name=name+'_Floor'; p.data.materials.append(mc)
 bpy.ops.mesh.primitive_cube_add(size=1, location=(x,1.2,.5))
 wall=bpy.context.object; wall.name=name+'_Backdrop'; wall.scale=(1.35,.08,.5); wall.data.materials.append(mc)
make_location('Village_Courtyard',-2.0, (.34,.25,.14))
make_location('Family_Living_Room',1.0,(.55,.42,.30))
make_location('Shop',4.0,(.28,.22,.12))
make_location('Clinic',7.0,(.72,.76,.78))

# Basic studio floor, camera, and lights for a preview render
floor_mat=mat('Studio floor',(.12,.14,.18))
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-.015))
floor=bpy.context.object; floor.name='Preview_Ground'; floor.data.materials.append(floor_mat)
bpy.ops.object.camera_add(location=(3.7,-6.8,2.4))
cam=bpy.context.object; cam.name='Preview_Camera'
cam.rotation_euler=(Vector((0,0,1.05))-cam.location).to_track_quat('-Z','Y').to_euler()
bpy.context.scene.camera=cam
for name,loc,power,size in [('Key',(4,-4,5),900,4),('Fill',(-4,-2,3),550,3),('Rim',(0,4,4),700,3)]:
 bpy.ops.object.light_add(type='AREA',location=loc)
 lamp=bpy.context.object; lamp.name=name; lamp.data.energy=power; lamp.data.shape='DISK'; lamp.data.size=size
 lamp.rotation_euler=(Vector((0,0,1.2))-lamp.location).to_track_quat('-Z','Y').to_euler()
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.render.resolution_x=900; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.frame_start=1; scene.frame_end=25

bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active=rig
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'akash_character.blend')); bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,'akash_character.glb'),export_format='GLB',export_animations=True)
open(os.path.join(OUT,'build_report.txt'),'w').write('Akash procedural character prototype. Includes basic humanoid armature, starter body actions, mouth cavity, teeth, tongue, A_Open and E_Smile shape keys, talking mouth cycle, camera, lights and floor. Phoneme shapes are generic and do not constitute automatic Bangla audio lip-sync. Model is a stylized prototype, not photorealistic.\\n')
print('AKASH BUILD FINISHED')
