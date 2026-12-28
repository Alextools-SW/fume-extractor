"""Generate R0.5 native Blender inspection scene from assembled/exploded GLBs.
Run: blender -b --python make_blender_r05.py -- <export directory>
"""
import sys
import json
from pathlib import Path
import bpy
from mathutils import Vector

base=Path(sys.argv[sys.argv.index('--')+1]).resolve()
names={
    '=>[0:1:1:3]':'01 Dirty chamber',
    '=>[0:1:1:4]':'02 Lower adapter',
    '=>[0:1:1:6]':'03 Lower filter seal',
    '=>[0:1:1:8]':'04 Filter cartridge reference',
    '=>[0:1:1:10]':'05 Upper filter seal',
    '=>[0:1:1:11]':'06 Upper adapter',
    '=>[0:1:1:13]':'07 Clean interface seal',
    '=>[0:1:1:15]':'08 Housing seal',
    '=>[0:1:1:16]':'09 Clean cap',
    '=>[0:1:1:18]':'10 Side port seal',
    '=>[0:1:1:19]':'11 Side hose spigot',
}
def bounds(obj):
    pts=[obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo=Vector([min(v[i] for v in pts) for i in range(3)])
    hi=Vector([max(v[i] for v in pts) for i in range(3)])
    return (lo+hi)/2,hi-lo

def read(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bpy.context.view_layer.update()
    objs={o.name:o for o in bpy.context.scene.objects if o.type=='MESH'}
    assert set(objs)==set(names),set(objs)
    return objs

exploded=read(base/'exploded.glb')
target={key:bounds(obj) for key,obj in exploded.items()}
assembled=read(base/'assembled.glb')
for key,obj in assembled.items():
    center,extent=bounds(obj)
    end,other_extent=target[key]
    assert (extent-other_extent).length<1e-5,(key,extent,other_extent)
    matrix=obj.matrix_world.copy()
    obj.parent=None
    obj.matrix_world=matrix
    obj.name=names[key]
    obj.data.name=names[key]
    obj.animation_data_clear()
    start=obj.location.copy()
    for frame,loc in [(1,start),(90,start+end-center),(180,start)]:
        obj.location=loc
        obj.keyframe_insert('location',frame=frame)
    for slot in obj.material_slots:
        mat=slot.material
        if mat and mat.use_nodes:
            shader=next((x for x in mat.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if shader: mat.diffuse_color=shader.inputs['Base Color'].default_value[:]
    print(obj.name,'explosion delta mm',tuple(round(1000*v,3) for v in end-center))

for obj in list(bpy.context.scene.objects):
    if obj.type=='EMPTY':
        bpy.data.objects.remove(obj,do_unlink=True)

scene=bpy.context.scene
scene.name='Fume extractor | R0.5 modular cartridge module'
scene.unit_settings.system='METRIC'
scene.unit_settings.length_unit='MILLIMETERS'
scene.frame_start=1
scene.frame_end=180
scene.render.fps=30
for frame,label in [(1,'ASSEMBLED'),(90,'EXPLODED'),(180,'ASSEMBLED')]:
    scene.timeline_markers.new(label,frame=frame)
scene.frame_set(90)
bpy.context.view_layer.update()
for key,obj in assembled.items():
    actual,_=bounds(obj)
    assert (actual-target[key][0]).length<1e-5,(obj.name,actual,target[key][0])
scene.frame_set(1)
bpy.context.view_layer.update()
for obj in bpy.context.scene.objects:
    obj.select_set(False)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.clip_start=.001
            space.clip_end=100
            space.shading.type='SOLID'
            space.shading.color_type='MATERIAL'
            space.overlay.show_floor=False
            space.overlay.show_axis_x=False
            space.overlay.show_axis_y=False
            region=space.region_3d
            region.view_location=(0,0,.24)
            region.view_rotation=Vector((1,-1,.85)).to_track_quat('Z','Y')
            region.view_distance=.85
            region.view_perspective='ORTHO'
bpy.ops.wm.save_as_mainfile(filepath=str(base/'modular-extractor.blend'),compress=True)

# Reopen exact saved scene and verify the persisted animation endpoint.
bpy.ops.wm.open_mainfile(filepath=str(base/'modular-extractor.blend'))
scene=bpy.context.scene
assert len([o for o in scene.objects if o.type=='MESH'])==11
scene.frame_set(90)
bpy.context.view_layer.update()
for key,name in names.items():
    center,_=bounds(bpy.data.objects[name])
    assert (center-target[key][0]).length<1e-5
report=base/'validation.json'
if report.exists():
    data=json.loads(report.read_text())
    data['blender']={'version':bpy.app.version_string,'glbs_imported':True,
                     'native_blend_reopened':True,'objects':11,
                     'exploded_endpoint_verified':True,'headset_tested':False}
    report.write_text(json.dumps(data,indent=2)+'\n')
