from collections.abc import Sequence
from dataclasses import dataclass
from os import PathLike

from common import Half, MagnetShape, vector2, vector3
from dataclass_wizard.mixins.yaml import YAMLWizard

Color = str | Sequence[float | str] | int


@dataclass
class Column:
    connect: int = 0
    cutout: bool = False
    keys: int = 1
    shift: vector2 = (0, 0)
    skip: bool = False
    splay: float = 0
    spread: float = 1
    stagger: float = 0


Columns = dict[str, Column]


@dataclass
class Component:
    visible: bool
    color: Color


@dataclass
class Screw(Component):
    counter_sink_diameter: float
    diameter: float
    drive_depth: float
    drive_width: float
    head_diameter: float
    head_angle: float
    hole_diameter: float
    minor_diameter: float
    offset: float = 0


@dataclass
class Screws:
    M2: Screw
    M3: Screw
    M4: Screw


@dataclass
class Base(Component):
    foot_length: float
    foot_width: float
    opening_clearance: float
    trackball_case_round: bool
    waist_point: vector3
    wall_thickness: float
    depth: float = 0
    height: float = 0
    width: float = 0


@dataclass
class Battery(Component):
    fillet_radius: float
    half: Half
    position: vector3
    size: vector3


@dataclass
class BTU(Component):
    adjust_screw: bool
    ball_diameter: float
    ball_height: float
    clearance: float
    flange_diameter: float
    flange_height: float
    housing_diameter: float
    housing_height: float
    model: str


@dataclass
class CenterBlock(Component):
    btu_angles: vector3
    rib_size: vector2
    screw_offsets: list[vector2]
    trackball_cutout_radius: float
    wall_thickness: float


@dataclass
class Desk(Component):
    size: vector3
    position: vector3


@dataclass
class Eye(Component):
    pupil_size: vector2
    position: vector3
    size: vector2


@dataclass
class Frame(Component):
    chord_angle: float
    fillet_radius: float
    lip_depth: float
    main_radius: float
    notch_depth: float
    screw_count: int
    thickness: float
    width: float = 0


@dataclass
class Hinge(Component):
    offsets: list[float]
    diameter: float
    fillet_radius: float
    multi_connector_width: float
    multi_spacing: float
    pin_diameter: float
    plate_count: int
    plate_thickness: float
    screw: Screw
    screw_position: float
    taper_pin_diameter: float
    taper_pin_position: float
    thickness: float
    height: float = 0
    width: float = 0


@dataclass
class Insert(Component):
    diameter: float
    height: float
    hole_diameter: float
    hole_depth: float
    wall_thickness: float


@dataclass
class KeycapProfile:
    height: float


@dataclass
class Keycap(Component):
    offset: vector3
    profile: KeycapProfile
    rows: list[int]
    spacing: vector2


@dataclass
class Magnet(Component):
    fillet_radius: float
    positions: list[vector3]
    shape: MagnetShape
    size: vector2 | vector3


@dataclass
class MagneticConnector(Component):
    lip: vector3
    lip_offset: float
    pcb_size: vector3
    position: vector3
    screw: Screw
    screw_offset: float
    size: vector3


@dataclass
class Plate(Component):
    radius_outer: float
    add_center: bool
    thickness: float


@dataclass
class PCB(Plate):
    clearance: float
    center_width: float = 0
    edge: float = 0
    position_z: float = 0
    radius_inner: float = 0
    screen_radius: float = 0


@dataclass
class BottomPlate(Plate):
    clearance: float
    center_width: float = 0
    edge: float = 0
    position_z: float = 0
    radius_inner: float = 0
    screen_radius: float = 0


@dataclass
class SwitchPlate(Plate):
    button_position: vector2
    button_rotation: float
    button_size: vector2
    chip_position: vector2
    chip_width: float
    clearance: float
    edge: float
    ffc_position_y: float
    ffc_size: vector2
    skirt_thickness: float
    center_width: float = 0
    position_z: float = 0
    radius_inner: float = 0
    screen_radius: float = 0
    skirt_height: float = 0


@dataclass
class TopPlate(Plate):
    center_radius: float
    radius_inner: float
    skirt_height: float
    skirt_thickness: float
    thumb_cutout_fillet: bool
    center_width: float = 0
    edge: float = 0
    position_z: float = 0
    screen_radius: float = 0


@dataclass
class Plates:
    Bottom: BottomPlate
    PCB: PCB
    Switch: SwitchPlate
    Top: TopPlate
    depth: float = 0


@dataclass
class PrintParameters:
    overhang_angle: float
    wall_thickness: float
    min_wall_thickness: float


@dataclass
class Screen(Component):
    bezel: float
    chip_size: vector3
    clearance: float
    display_area: vector2
    fillet_radius: float
    half: Half
    hole_count: int
    hole_id: float
    hole_od: float
    hole_spacing: float
    pcb_size: vector3
    position: float
    size: vector3


@dataclass
class SwitchColors:
    bottom: Color
    stem: Color
    top: Color


@dataclass
class SwitchHeight:
    stem: float
    upper: float
    lower: float
    legs: float


@dataclass
class SwitchModel:
    cutout: vector2
    height: SwitchHeight
    max_travel: float
    name: str
    plate_thickness: float
    radius: float


@dataclass
class Switch(Component):
    colors: SwitchColors
    model: SwitchModel
    color = 0


@dataclass
class Trackball(Component):
    diameter: float
    position_y: float
    clearance: float


@dataclass
class TrackballSensor(Component):
    angle: float
    bottom_chip_size: vector3
    chip_size: vector3
    clearance: float
    holder_height: float
    holder_thickness: float
    hole_size: float
    hook_angle: float
    hook_thickness: float
    lens_size: vector3
    optical_center: float
    pcb_size: vector3
    screw: Screw
    screw_position: vector2


@dataclass
class USBPort(Component):
    cut_size: vector3
    cut_radius: float
    half: Half
    inside_depth: float
    position: vector3
    radius: float
    size: vector3
    thickness: float
    tongue_size: vector3
    tongue_radius: float


@dataclass
class Parameters(YAMLWizard):
    main_half: Half
    tent_angle: float
    center_width: float
    pivot_depth: float
    Print: PrintParameters
    Columns: Columns
    Base: Base
    Battery: Battery
    BTU: BTU
    CenterBlock: CenterBlock
    Desk: Desk
    Eye: Eye
    Frame: Frame
    Hinge: Hinge
    Insert: Insert
    Keycap: Keycap
    Magnet: Magnet
    MagneticConnector: MagneticConnector
    Plates: Plates
    Screen: Screen
    Screws: Screws
    Switch: Switch
    Trackball: Trackball
    TrackballSensor: TrackballSensor
    USBPort: USBPort
    height: float = 0
    spacing: vector2 = (0, 0)
    key_height: float = 0


def load_parameters(parameter_path: PathLike | str) -> Parameters:
    """Load parameters from a YAML file."""
    return Parameters.from_yaml_file(parameter_path)  # ty: ignore[invalid-explicit-return]


if __name__ == "__main__":
    from importlib import resources

    import androphage

    print(
        load_parameters(
            str(resources.files(androphage).joinpath("assets/androphage.yaml"))
        )
    )
