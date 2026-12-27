"""Generate native Blender scene from the R0.3 export pair.
Run: blender -b --python make_blender.py -- <directory containing assembled.glb and exploded.glb>
"""
import sys
from pathlib import Path
import bpy
from mathutils import Vector

base=Path(sys.argv[sys.argv.index('--')+1]).resolve() if '--' in sys.argv else Path.cwd()
names={
    '=>[0:1:1:3]':'01 Filter holder',
    '=>[0:1:1:4]':'02 Intake plenum',
    '=>[0:1:1:5]':'03 Outlet plenum',
    '=>[0:1:1:7]':'04 HEPA cartridge reference',
    '=>[0:1:1:9]':'05 Lower gasket reference',
    '=>[0:1:1:11]':'06 Upper gasket reference',
    '=>[0:1:1:13]':'07 Fan frame reference',
    '=>[0:1:1:14]':'08 Fan hub reference',
}
def bounds(obj):
    pts=[obj.matrix_world @ v for v in (Vector(c) for c in obj.bound_box)]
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
    # Detach each mesh, preserving placement; animate pure translation measured
    # from the two validated geometry exports, including geometry-baked offsets.
    m=obj.matrix_world.copy()
    obj.parent=None
    obj.matrix_world=m
    obj.name=names[key]
    obj.data.name=names[key]
    obj.animation_data_clear()
    start=obj.location.copy()
    obj.location=start
    obj.keyframe_insert('location',frame=1)
    obj.location=start+(end-center)
    obj.keyframe_insert('location',frame=90)
    obj.location=start
    obj.keyframe_insert('location',frame=180)
    for slot in obj.material_slots:
        mat=slot.material
        if mat and mat.use_nodes:
            principled=next((x for x in mat.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if principled: mat.diffuse_color=principled.inputs['Base Color'].default_value[:]
    print(obj.name,'explosion delta mm',tuple(round(1000*v,3) for v in end-center))

for obj in list(bpy.context.scene.objects):
    if obj.type=='EMPTY':
        bpy.data.objects.remove(obj,do_unlink=True)

scene=bpy.context.scene
scene.name='Fume extractor | R0.3'
scene.unit_settings.system='METRIC'
scene.unit_settings.length_unit='MILLIMETERS'
scene.frame_start=1
scene.frame_end=180
scene.render.fps=30
scene.timeline_markers.new('ASSEMBLED',frame=1)
scene.timeline_markers.new('EXPLODED',frame=90)
scene.timeline_markers.new('ASSEMBLED',frame=180)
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
            region.view_location=(0,0,0)
            region.view_rotation=Vector((1,-1,.85)).to_track_quat('Z','Y')
            region.view_distance=.51
            region.view_perspective='ORTHO'
bpy.ops.wm.save_as_mainfile(filepath=str(base/'compact-extractor.blend'),compress=True)
