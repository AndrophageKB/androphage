import build123d as bd
import layout
import parameters
from center_block import CenterBlock
from common import cosd, sind, tand
from frame import Frame
from ocp_vscode import show
from plate import Plate, PlateType

p = layout.set_derived_parameters(
    parameters.load_parameters("cad/androphage.yaml")
)

case_left = Frame(p)

case_left += (
    bd.Pos(
        -p.Plates.Top.thickness * sind(p.tent_angle),
        p.Frame.lip_depth,
        -p.Plates.Top.thickness * cosd(p.tent_angle),
    )
    * bd.Rot(Y=p.tent_angle)
    * CenterBlock(p)
)

case_left += bd.Pos(
    -p.Plates.Top.thickness * tand(p.tent_angle), 0, -p.Plates.Top.thickness
) * Plate(p, plate_type=PlateType.TOP, draft_center=True)

case_left = bd.Rot(X=180) * case_left
case_left.label = "Case Left"

case_right = bd.mirror(case_left, about=bd.Plane.YZ).move(bd.Pos(X=2))
case_right.label = "Case Right"

bd.export_stl(to_export=case_left, file_path="cad/production/case_left.stl")
bd.export_stl(to_export=case_right, file_path="cad/production/case_right.stl")
bd.export_stl(
    to_export=case_left + case_right,
    file_path="cad/production/case_combined.stl",
)
bd.export_step(
    to_export=case_left + case_right,
    file_path="cad/production/case_combined.step",
)
show(case_left, case_right)
