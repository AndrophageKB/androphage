import build123d as bd
import layout
import parameters
from center_block import CenterBlock
from common import Half, cosd, half_names, sind, tand
from frame import Frame
from ocp_vscode import show
from plate import Plate, PlateType

p = layout.set_derived_parameters(
    parameters.load_parameters("cad/assets/androphage.yaml")
)

cases: dict[Half, bd.Part] = {}

for half in Half:
    case = Frame(p, usb_cutout=(half == Half.RIGHT))

    case += (
        bd.Pos(
            -p.Plates.Top.thickness * sind(p.tent_angle),
            p.Frame.lip_depth,
            -p.Plates.Top.thickness * cosd(p.tent_angle),
        )
        * bd.Rot(Y=p.tent_angle)
        * CenterBlock(p, half=half)
    )

    case += bd.Pos(
        -p.Plates.Top.thickness * tand(p.tent_angle), 0, -p.Plates.Top.thickness
    ) * Plate(p, plate_type=PlateType.TOP, draft_center=True, half=half)
    # Flip the case half upside down into the position it will be printed in.
    case = bd.Rot(X=180) * case
    if half == Half.RIGHT:
        case = bd.Part(bd.mirror(case, about=bd.Plane.YZ))
    case.label = f"Case {half_names[half].title()}"
    cases[half] = case
    bd.export_stl(
        to_export=case,
        file_path=f"cad/production/case_{half_names[half]}.stl",
    )

bd.export_stl(
    to_export=cases[Half.LEFT] + cases[Half.RIGHT],
    file_path="cad/production/case_combined.stl",
)
bd.export_step(
    to_export=cases[Half.LEFT] + cases[Half.RIGHT],
    file_path="cad/production/case_combined.step",
)
show(*cases.values())
