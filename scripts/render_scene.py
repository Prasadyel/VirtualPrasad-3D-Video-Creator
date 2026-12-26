import bpy
import math
import os
from mathutils import Vector

# Original procedural 3D motion scene. No third-party models or textures.
title = os.environ.get("VIDEO_TITLE", "Virtual Prasad")
fmt = os.environ.get("VIDEO_FORMAT", "vertical")
seconds = max(4, min(20, int(os.environ.get("VIDEO_SECONDS", "8"))))

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT" if bpy.app.version >= (4, 2, 0) else "BLENDER_EEVEE"
scene.render.resolution_x = 1080 if fmt == "vertical" else 1920
scene.render.resolution_y = 1920 if fmt == "vertical" else 1080
scene.render.resolution_percentage = 60
scene.render.fps = 24
scene.frame_end = seconds * scene.render.fps
scene.render.image_settings.file_format = "PNG"

# Dark studio world and floor
world = bpy.data.worlds.new("VirtualPrasad World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.008, 0.014, 0.04, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.35

def material(name, color, metallic=0.0, roughness=0.35, emission=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Metallic"].default_value = metallic
    bs.inputs["Roughness"].default_value = roughness
    if emission:
        emission_input = bs.inputs.get("Emission Color") or bs.inputs.get("Emission")
        if emission_input:
            emission_input.default_value = (*color, 1)
        strength_input = bs.inputs.get("Emission Strength")
        if strength_input:
            strength_input.default_value = emission
    return m

blue = material("Electric Blue", (0.015, 0.22, 0.95), 0.65, 0.22, 0.25)
gold = material("Warm Gold", (1.0, 0.42, 0.055), 0.7, 0.25, 0.15)
white = material("Soft White", (0.82, 0.9, 1.0), 0.15, 0.3, 0.1)
floor_mat = material("Midnight Floor", (0.012, 0.02, 0.055), 0.25, 0.3)

bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -1.25))
floor = bpy.context.object
floor.name = "Studio Floor"
floor.data.materials.append(floor_mat)

# Floating metallic geometric forms
bpy.ops.mesh.primitive_torus_add(major_radius=1.45, minor_radius=0.045, major_segments=96, minor_segments=12)
ring = bpy.context.object
ring.name = "Orbit Ring"
ring.data.materials.append(gold)
ring.rotation_euler = (math.radians(68), math.radians(12), 0)
ring.keyframe_insert(data_path="rotation_euler", frame=1)
ring.rotation_euler.z = math.radians(360)
ring.keyframe_insert(data_path="rotation_euler", frame=scene.frame_end)

bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.72, location=(0, 0, 0))
orb = bpy.context.object
orb.name = "Blue Core"
orb.data.materials.append(blue)
orb.scale = (0.8, 1.0, 0.8)
orb.keyframe_insert(data_path="scale", frame=1)
orb.scale = (1.0, 1.2, 1.0)
orb.keyframe_insert(data_path="scale", frame=scene.frame_end)

# 3D title facing camera
bpy.ops.object.text_add(location=(0, -0.15, 1.25), rotation=(math.radians(90), 0, 0))
txt = bpy.context.object
txt.name = "3D Title"
txt.data.body = title[:42]
txt.data.align_x = "CENTER"
txt.data.align_y = "CENTER"
txt.data.size = 0.52 if len(title) < 22 else 0.34
txt.data.extrude = 0.035
txt.data.bevel_depth = 0.008
txt.data.materials.append(white)

# Camera with subtle animated push-in
bpy.ops.object.camera_add(location=(0, -8.5, 2.1))
cam = bpy.context.object
scene.camera = cam
cam.data.lens = 52
def point_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
point_at(cam, (0, 0, 0.15))
cam.location.z = 2.1
cam.keyframe_insert(data_path="location", frame=1)
cam.location.y = -7.5
cam.keyframe_insert(data_path="location", frame=scene.frame_end)

def area_light(name, location, energy, color, size):
    bpy.ops.object.light_add(type="AREA", location=location)
    light = bpy.context.object
    light.name = name
    light.data.energy = energy
    light.data.color = color
    light.data.shape = "DISK"
    light.data.size = size
    point_at(light, (0, 0, 0))
area_light("Blue Key", (4, -4, 5), 950, (0.22, 0.42, 1.0), 5)
area_light("Warm Rim", (-4, 1, 3), 1100, (1.0, 0.35, 0.08), 4)
area_light("Soft Fill", (0, -5, 1), 400, (0.55, 0.72, 1.0), 4)

# Smooth interpolation for motion
for obj in scene.objects:
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for key in fc.keyframe_points:
                key.interpolation = "BEZIER"

scene.render.image_settings.color_mode = "RGBA"
scene.view_settings.view_transform = "Standard"
scene.frame_set(1)
output_dir = os.path.abspath("output")
os.makedirs(output_dir, exist_ok=True)
scene.camera.data.lens = 52
print("Render output directory:", output_dir, flush=True)
for frame in range(1, scene.frame_end + 1):
    scene.frame_set(frame)
    scene.render.filepath = os.path.join(output_dir, "frame_%04d.png" % frame)
    bpy.ops.render.render(write_still=True)
print("Rendered frame count:", scene.frame_end, flush=True)
