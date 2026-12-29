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
import colorsys
def make_cast_person(role, x, y, gender, age, outfit, skin_color, hair_color, height=1.0, variant=0):
 coll=bpy.data.collections.new('CAST_'+role.replace(' ','_')); bpy.context.scene.collection.children.link(coll)
 clothes=cast_mat(role+'_clothes',outfit); face=cast_mat(role+'_skin',skin_color); hairm=cast_mat(role+'_hair',hair_color)
 shoe=white; z=height; made=[]
 def keep(o):
  for cc in list(o.users_collection): cc.objects.unlink(o)
  coll.objects.link(o); made.append(o); return o
 # Shape variation: distinct head proportions and facial geometry.
 face_shapes=[(1.00,1.00,1.00),(1.12,.94,.92),(.91,1.06,1.08),(1.08,.92,1.12),(.94,1.10,.94)]
 fw,fd,fh=face_shapes[variant%len(face_shapes)]
 keep(cast_ball(role+'_Torso',(x,y,1.02*z),(.22*z,.13*z,.30*z),clothes))
 keep(cast_ball(role+'_Head',(x,y-.005,1.52*z),(.17*z*fw,.15*z*fd,.20*z*fh),face))
 # Hair cap and variable fringe / side locks.
 keep(cast_ball(role+'_Hair',(x,y+.012,1.68*z),(.18*z*fw,.16*z,.09*z*(1+(variant%3)*.12)),hairm))
 for side in [-1,1]:
  eye_x=x+side*(.06*z*(.92+(variant%4)*.05))
  eye_y=y-.145*z
  keep(cast_ball(role+'_EyeWhite_'+str(side),(eye_x,eye_y,1.55*z),(.024*z,.012*z,.026*z),white))
  keep(cast_ball(role+'_Pupil_'+str(side),(eye_x,eye_y-.012*z,1.55*z),(.012*z,.008*z,.016*z),dark))
  keep(cast_ball(role+'_Eyebrow_'+str(side),(eye_x,y-.151*z,1.595*z),(.035*z,.012*z,.009*z),hairm))
  keep(cast_cylinder(role+'_Arm_'+str(side),(x+side*.19*z,y,1.22*z),(x+side*.29*z,y-.01,.78*z),.055*z,clothes))
  keep(cast_ball(role+'_Hand_'+str(side),(x+side*.29*z,y-.01,.76*z),(.05*z,.05*z,.06*z),face))
  keep(cast_cylinder(role+'_Leg_'+str(side),(x+side*.09*z,y,.78*z),(x+side*.10*z,y-.01,.18*z),.07*z,clothes))
  keep(cast_ball(role+'_Shoe_'+str(side),(x+side*.10*z,y-.06,.10*z),(.09*z,.15*z,.05*z),shoe))
 # Nose and mouth are separate, visible facial features.
 keep(cast_ball(role+'_Nose',(x,y-.158*z,1.505*z),(.025*z,.028*z,.040*z),face))
 mouth_mat=cast_mat(role+'_mouth',(.20,.045,.055))
 keep(cast_ball(role+'_Mouth',(x,y-.157*z,1.445*z),(.035*z,.012*z,.010*z),mouth_mat))
 if gender=='woman':
  scarf=cast_mat(role+'_scarf',(.25+.05*(variant%5),.12+.04*(variant%4),.28+.05*(variant%3)))
  keep(cast_ball(role+'_Scarf',(x,y-.115*z,1.20*z),(.23*z,.035*z,.30*z),scarf))
 if age=='elder' or variant%7==0:
  keep(cast_ball(role+'_Beard',(x,y-.14*z,1.40*z),(.09*z,.045*z,.10*z),hairm))
 if variant%6==0:
  # Glasses for selected characters.
  for side in [-1,1]:
   keep(cast_ball(role+'_Glasses_'+str(side),(x+side*.06*z,y-.164*z,1.55*z),(.045*z,.012*z,.038*z),dark))
 # Distinct hat/headwear accents for some roles.
 if variant%9==0:
  hatm=cast_mat(role+'_headwear',(.12,.16,.22))
  keep(cast_ball(role+'_Cap',(x,y+.005*z,1.77*z),(.16*z,.15*z,.045*z),hatm))
 root=bpy.data.objects.new(role+'_ROOT',None); coll.objects.link(root)
 for ob in made: ob.parent=root
 return root
roles=[
('Mother','woman','elder'),('Father','man','elder'),('Brother','man','adult'),('Sister','woman','adult'),('Wife','woman','adult'),('Husband','man','adult'),('Baby','child','child'),('Toddler','child','child'),('Teen_Boy','man','teen'),('Teen_Girl','woman','teen'),
('Grandmother','woman','elder'),('Grandfather','man','elder'),('Uncle_Paternal','man','adult'),('Aunt_Paternal','woman','adult'),('Uncle_Maternal','man','adult'),('Aunt_Maternal','woman','adult'),('Cousin_Boy','man','teen'),('Cousin_Girl','woman','teen'),('Nephew','man','child'),('Niece','woman','child'),
('Father_In_Law','man','elder'),('Mother_In_Law','woman','elder'),('Brother_In_Law','man','adult'),('Sister_In_Law','woman','adult'),('Son_In_Law','man','adult'),('Daughter_In_Law','woman','adult'),('Co_Wife','woman','adult'),('Newlywed_Groom','man','adult'),('Newlywed_Bride','woman','adult'),('Widower','man','elder'),
('Best_Friend_Male','man','adult'),('Best_Friend_Female','woman','adult'),('Village_Elder','man','elder'),('Village_Matron','woman','elder'),('Chairman','man','adult'),('Ward_Member','man','adult'),('Village_Secretary','man','adult'),('Imam','man','elder'),('Muezzin','man','adult'),('Community_Volunteer','woman','adult'),
('School_Teacher_Male','man','adult'),('School_Teacher_Female','woman','adult'),('Headmaster','man','elder'),('College_Student_Male','man','teen'),('College_Student_Female','woman','teen'),('Primary_Student_Boy','man','child'),('Primary_Student_Girl','woman','child'),('Private_Tutor','woman','adult'),('Librarian','man','adult'),('Principal','woman','elder'),
('Doctor_Male','man','adult'),('Doctor_Female','woman','adult'),('Nurse','woman','adult'),('Pharmacist','man','adult'),('Dentist','woman','adult'),('Patient_Elder','man','elder'),('Patient_Child','child','child'),('Ambulance_Paramedic','man','adult'),('Clinic_Receptionist','woman','adult'),('Midwife','woman','adult'),
('Shopkeeper','man','elder'),('Grocery_Cashier','woman','adult'),('Market_Vendor','man','adult'),('Fruit_Seller','woman','adult'),('Tailor','man','adult'),('Barber','man','adult'),('Restaurant_Chef','man','adult'),('Waiter','man','adult'),('Tea_Stall_Owner','man','elder'),('Delivery_Rider','man','adult'),
('Farmer','man','elder'),('Farm_Woman','woman','adult'),('Fisherman','man','adult'),('Day_Labourer','man','adult'),('Construction_Worker','man','adult'),('Electrician','man','adult'),('Plumber','man','adult'),('Mechanic','man','adult'),('Rickshaw_Puller','man','elder'),('Garment_Worker','woman','adult'),
('Police_Officer','man','adult'),('Female_Police','woman','adult'),('Firefighter','man','adult'),('Army_Soldier','man','adult'),('Security_Guard','man','elder'),('Lawyer','woman','adult'),('Judge','man','elder'),('Government_Officer','man','adult'),('Banker','woman','adult'),('Journalist','man','adult'),
('Bus_Driver','man','adult'),('Truck_Driver','man','elder'),('Train_Conductor','man','adult'),('Airline_Crew','woman','adult'),('Hotel_Manager','man','adult'),('Housekeeper','woman','adult'),('Social_Worker','woman','adult'),('Wedding_Guest_Male','man','adult'),('Wedding_Guest_Female','woman','adult'),('Tourist','man','adult')
]
skin_palette=[(.55,.31,.22),(.68,.43,.32),(.42,.23,.16),(.76,.56,.43),(.59,.36,.25),(.48,.29,.22),(.72,.48,.35),(.36,.20,.14),(.63,.40,.30),(.82,.63,.50)]
hair_palette=[(.015,.012,.012),(.10,.055,.025),(.22,.16,.10),(.38,.34,.29),(.06,.08,.12),(.28,.10,.06)]
for i,(role,gender,age) in enumerate(roles):
 hue=(i*0.61803398875)%1.0
 rgb=colorsys.hsv_to_rgb(hue,.52,.78)
 outfit=tuple(.10+.78*c for c in rgb)
 skin_color=skin_palette[i%len(skin_palette)]
 hair_color=hair_palette[(i*3+i//7)%len(hair_palette)]
 col=(i%10); row=(i//10)
 px=-7.2+col*1.6; py=4.0+row*1.7
 height=.62 if age=='child' else (.86 if age=='teen' else (0.90 if age=='elder' else 1.0))
 make_cast_person(role,px,py,gender,age,outfit,skin_color,hair_color,height,i)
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
open(os.path.join(OUT,'build_report.txt'),'w').write('Akash 3D character library. Includes 100 individually named stylized cast characters with varied face proportions, eyes, nose, mouth, skin tones, hair colors, outfit colors, ages and roles; plus Akash starter rig and animation actions. The 100 cast models are grouped and movable as separate collections but are not yet individually bone-deformation rigged. Bangla audio lip-sync is not automatic.\\n')
print('AKASH BUILD FINISHED')

# Export each cast character as its own portable GLB for the mobile web library.
import json
MODEL_DIR=os.path.join(OUT,'site','models')
os.makedirs(MODEL_DIR,exist_ok=True)
character_index=[]
for idx,(role,gender,age) in enumerate(roles):
 coll=bpy.data.collections.get('CAST_'+role.replace(' ','_'))
 if not coll:
  raise RuntimeError('Missing character collection: '+role)
 bpy.ops.object.select_all(action='DESELECT')
 export_objects=list(coll.objects)
 for ob in export_objects:
  ob.select_set(True)
 if not export_objects:
  raise RuntimeError('Empty character collection: '+role)
 bpy.context.view_layer.objects.active=next((o for o in export_objects if o.type=='MESH'),export_objects[0])
 filename=role.lower()+'.glb'
 bpy.ops.export_scene.gltf(filepath=os.path.join(MODEL_DIR,filename),export_format='GLB',use_selection=True)
 character_index.append({'id':role.lower(),'name':role.replace('_',' '),'role':role.replace('_',' '),'age':age,'gender':gender,'file':'models/'+filename,'x':-7.2+(idx%10)*1.6,'y':4.0+(idx//10)*1.7})
bpy.ops.object.select_all(action='DESELECT')
with open(os.path.join(OUT,'site','characters.json'),'w',encoding='utf-8') as fp:
 json.dump(character_index,fp,ensure_ascii=False,indent=2)
print('EXPORTED INDIVIDUAL CAST MODELS:',len(character_index))

