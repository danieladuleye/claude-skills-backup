"""Read-only Blender audit for Roblox-bound mesh assets.

Run with Blender:
    blender asset.blend --background --python audit_blender_asset.py

With the Blender MCP, pass optional args such as:
    {"collection": "Export", "max_triangles": 20000, "require_uv": true}

The script prints JSON and sets ``__result__`` for MCP callers.
"""

from __future__ import annotations

import json
import math
import sys
from typing import Any

import bmesh
import bpy
from mathutils import Vector


def _cli_args() -> dict[str, Any]:
    values: dict[str, Any] = {}
    if "--" not in sys.argv:
        return values
    tokens = iter(sys.argv[sys.argv.index("--") + 1 :])
    for token in tokens:
        if token == "--collection":
            values["collection"] = next(tokens, "")
        elif token == "--max-triangles":
            values["max_triangles"] = int(next(tokens, "20000"))
        elif token == "--require-uv":
            values["require_uv"] = True
        elif token == "--selected":
            values["selected"] = True
    return values


def _options() -> dict[str, Any]:
    values = {
        "collection": None,
        "max_triangles": 20_000,
        "require_uv": False,
        "selected": False,
    }
    values.update(_cli_args())
    mcp_args = globals().get("args", {}) or {}
    if isinstance(mcp_args, dict):
        values.update(mcp_args)
    values["max_triangles"] = int(values["max_triangles"])
    values["require_uv"] = bool(values["require_uv"])
    values["selected"] = bool(values["selected"])
    return values


def _mesh_objects(options: dict[str, Any]) -> list[bpy.types.Object]:
    collection_name = options.get("collection")
    if collection_name:
        collection = bpy.data.collections.get(str(collection_name))
        if collection is None:
            raise ValueError(f"Collection not found: {collection_name}")
        candidates = list(collection.all_objects)
    elif options.get("selected"):
        candidates = list(bpy.context.selected_objects)
    else:
        candidates = list(bpy.context.scene.objects)

    return sorted(
        (
            obj
            for obj in candidates
            if obj.type == "MESH"
            and not obj.hide_get()
            and not obj.hide_render
        ),
        key=lambda obj: obj.name.casefold(),
    )


def _near(value: float, target: float, tolerance: float = 1e-5) -> bool:
    return math.isclose(value, target, rel_tol=tolerance, abs_tol=tolerance)


def _vector(values: Vector) -> list[float]:
    return [round(float(value), 6) for value in values]


def _evaluated_counts(
    obj: bpy.types.Object, depsgraph: bpy.types.Depsgraph
) -> tuple[int, int, int]:
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        mesh.calc_loop_triangles()
        return len(mesh.vertices), len(mesh.polygons), len(mesh.loop_triangles)
    finally:
        evaluated.to_mesh_clear()


def _topology(obj: bpy.types.Object) -> dict[str, Any]:
    bm = bmesh.new()
    try:
        bm.from_mesh(obj.data)
        bm.normal_update()
        loose_vertices = sum(1 for vertex in bm.verts if not vertex.link_edges)
        non_manifold_edges = sum(1 for edge in bm.edges if not edge.is_manifold)
        boundary_edges = sum(1 for edge in bm.edges if edge.is_boundary)
        zero_area_faces = sum(1 for face in bm.faces if face.calc_area() <= 1e-12)
        signed_volume = None
        if bm.faces and non_manifold_edges == 0:
            signed_volume = float(bm.calc_volume(signed=True))
        return {
            "loose_vertices": loose_vertices,
            "non_manifold_edges": non_manifold_edges,
            "boundary_edges": boundary_edges,
            "zero_area_faces": zero_area_faces,
            "signed_volume": (
                round(signed_volume, 6) if signed_volume is not None else None
            ),
        }
    finally:
        bm.free()


def _world_bounds(objects: list[bpy.types.Object]) -> dict[str, list[float]] | None:
    if not objects:
        return None
    points = [
        obj.matrix_world @ Vector(corner)
        for obj in objects
        for corner in obj.bound_box
    ]
    minimum = Vector(
        (
            min(point.x for point in points),
            min(point.y for point in points),
            min(point.z for point in points),
        )
    )
    maximum = Vector(
        (
            max(point.x for point in points),
            max(point.y for point in points),
            max(point.z for point in points),
        )
    )
    return {
        "min": _vector(minimum),
        "max": _vector(maximum),
        "size": _vector(maximum - minimum),
        "center": _vector((minimum + maximum) / 2.0),
    }


def _audit_object(
    obj: bpy.types.Object,
    depsgraph: bpy.types.Depsgraph,
    max_triangles: int,
    require_uv: bool,
) -> dict[str, Any]:
    vertex_count, polygon_count, triangle_count = _evaluated_counts(obj, depsgraph)
    topology = _topology(obj)
    warnings: list[str] = []

    if triangle_count > max_triangles:
        warnings.append(
            f"Evaluated triangle count {triangle_count} exceeds {max_triangles}."
        )
    if topology["non_manifold_edges"]:
        warnings.append(
            f"{topology['non_manifold_edges']} non-manifold edge(s); "
            "Roblox general geometry should be watertight."
        )
    if topology["zero_area_faces"]:
        warnings.append(f"{topology['zero_area_faces']} zero-area face(s).")
    if topology["loose_vertices"]:
        warnings.append(f"{topology['loose_vertices']} loose vertex/vertices.")
    if topology["signed_volume"] is not None and topology["signed_volume"] < 0:
        warnings.append("Negative signed volume; inspect face orientation.")

    has_uv = bool(obj.data.uv_layers)
    if require_uv and not has_uv:
        warnings.append("No UV map, but UVs were required for this audit.")

    scale = obj.scale
    if not all(_near(component, 1.0) for component in scale):
        warnings.append(f"Object scale is not applied: {_vector(scale)}.")
    if obj.matrix_world.to_3x3().determinant() < 0:
        warnings.append("World transform has a negative determinant/mirrored scale.")

    material_slots = [
        slot.material.name if slot.material else None for slot in obj.material_slots
    ]
    if any(material is None for material in material_slots):
        warnings.append("One or more empty material slots.")

    modifier_names = [f"{modifier.name}:{modifier.type}" for modifier in obj.modifiers]
    if modifier_names:
        warnings.append(
            "Unapplied modifiers exist; verify that the evaluated export is intentional."
        )

    return {
        "name": obj.name,
        "mesh_data": obj.data.name,
        "evaluated_vertices": vertex_count,
        "source_polygons": polygon_count,
        "evaluated_triangles": triangle_count,
        "dimensions": _vector(obj.dimensions),
        "location": _vector(obj.location),
        "rotation_euler_degrees": [
            round(math.degrees(float(value)), 5) for value in obj.rotation_euler
        ],
        "scale": _vector(scale),
        "origin_world": _vector(obj.matrix_world.translation),
        "uv_layers": [layer.name for layer in obj.data.uv_layers],
        "materials": material_slots,
        "modifiers": modifier_names,
        "topology": topology,
        "warnings": warnings,
    }


def run_audit() -> dict[str, Any]:
    options = _options()
    objects = _mesh_objects(options)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    reports = [
        _audit_object(
            obj,
            depsgraph,
            options["max_triangles"],
            options["require_uv"],
        )
        for obj in objects
    ]

    mesh_users: dict[str, list[str]] = {}
    for obj in objects:
        mesh_users.setdefault(obj.data.name, []).append(obj.name)
    shared_mesh_data = {
        mesh_name: names
        for mesh_name, names in mesh_users.items()
        if len(names) > 1
    }

    unique_materials = sorted(
        {
            material
            for report in reports
            for material in report["materials"]
            if material is not None
        },
        key=str.casefold,
    )
    all_warnings = [
        {"object": report["name"], "message": warning}
        for report in reports
        for warning in report["warnings"]
    ]

    return {
        "blend_file": bpy.data.filepath or None,
        "scope": {
            "collection": options.get("collection"),
            "selected": options.get("selected"),
            "require_uv": options.get("require_uv"),
        },
        "roblox_limits": {
            "max_triangles_per_individual_mesh": options["max_triangles"],
            "note": (
                "20,000 is the current general Roblox platform limit; "
                "use a lower project target when density or reuse requires it."
            ),
        },
        "summary": {
            "mesh_objects": len(reports),
            "evaluated_triangles_total": sum(
                report["evaluated_triangles"] for report in reports
            ),
            "unique_mesh_datablocks": len(mesh_users),
            "unique_materials": len(unique_materials),
            "warning_count": len(all_warnings),
        },
        "world_bounds": _world_bounds(objects),
        "shared_mesh_data": shared_mesh_data,
        "materials": unique_materials,
        "warnings": all_warnings,
        "objects": reports,
    }


__result__ = run_audit()
print("ROBLOX_ASSET_AUDIT=" + json.dumps(__result__, sort_keys=True))

