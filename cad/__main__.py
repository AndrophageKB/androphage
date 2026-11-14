from argparse import ArgumentParser

import build123d as bd
from androphage.androphage import Androphage
from ocp_vscode import show

parser = ArgumentParser()
parser.add_argument("--angle", "--max-angle", "-a", nargs=1, default=100)
parser.add_argument("--count", "-c", nargs=1, default=1)
parser.add_argument("--spacing", "-s", nargs=1, default=150)
parser.add_argument(
    "--joints", "--render-joints", "-j", action="store_true"
)
parser.add_argument("--keys", "--render-keys", "-k", action="store_true")
args = parser.parse_args()
try:
    angle_step = args.angle / (args.count - 1)
except ZeroDivisionError:
    angle_step = 0
boards: list[bd.Part] = []
for i in range(args.count):
    board = bd.Pos(
        Y=i * args.spacing - args.count * args.spacing / 2
    ) * Androphage(angle=i * angle_step, render_keys=args.keys)
    board.label = f"Androphage {i * angle_step}°"
    boards.append(board)
show(boards, render_joints=args.joints)