"""Turn a Forma GLB into an editable six-second Blender hero shot."""
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def main():
    source, destination = (Path(path).resolve() for path in sys.argv[sys.argv.index("--") + 1:])
    if not source.is_file() or source.suffix.lower() != ".glb":
        raise ValueError("supply an existing .glb")
    if destination.suffix.lower() != ".blend" or destination.exists():
        raise ValueError("supply a new .blend filename")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(source))
    scene = bpy.context.scene
    mesh_objects = [obj for obj in scene.objects if obj.type == "MESH"]
    if not mesh_objects:
        raise ValueError("GLB imports no mesh")
    bounds = [obj.matrix_world @ Vector(corner) for obj in mesh_objects for corner in obj.bound_box]
    center = (Vector(tuple(min(p[i] for p in bounds) for i in range(3))) +
              Vector(tuple(max(p[i] for p in bounds) for i in range(3)))) / 2
    radius = max((p - center).length for p in bounds)
    if radius <= 0:
        raise ValueError("GLB has degenerate bounds")

    root = bpy.data.objects.new("Hero turntable", None)
    scene.collection.objects.link(root)
    root.location = center
    bpy.context.view_layer.update()
    for obj in list(scene.objects):
        if obj != root and obj.parent is None:
            transform = obj.matrix_world.copy()
            obj.parent = root
            obj.matrix_world = transform
    for frame, rotation in ((1, -22), (72, 9), (144, 29)):
        root.rotation_euler.z = math.radians(rotation)
        root.keyframe_insert(data_path="rotation_euler", frame=frame)

    bpy.ops.object.camera_add(location=center + radius * Vector((2.0, -3.6, 2.4)))
    camera = bpy.context.object
    camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 45
    scene.camera = camera
    bpy.ops.object.light_add(type="AREA", location=center + radius * Vector((-1, -2, 3)))
    light = bpy.context.object
    light.rotation_euler = (center - light.location).to_track_quat("-Z", "Y").to_euler()
    light.data.energy = 1600 * radius**2
    light.data.shape = "DISK"
    light.data.size = 2.5 * radius
    world = bpy.data.worlds.new("Studio background")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.11, 0.15, 0.22, 1)
    scene.world = world
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 16
    scene.render.resolution_x, scene.render.resolution_y = 960, 540
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1, 144
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(destination))


if __name__ == "__main__":
    main()
