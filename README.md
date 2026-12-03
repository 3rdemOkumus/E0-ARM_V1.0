# E0-ARM V1.0 — Robot arm CAD portfolio

![Assembled E0-ARM V1.0](previews/assembly/iso.png)

Parametric robot arm and parallel-jaw gripper designed in SolidCraft. This repository keeps the native `.sc` designs and `.sc.bak` backups in their original locations. Neutral STEP exports and PNG previews are generated alongside them without changing the sources.

## Explore the model

| Item | Location |
| --- | --- |
| Native assembly | [`E0-ARM_V1.0_Montaj.sc`](E0-ARM_V1.0_Montaj.sc) |
| Assembled STEP | [`exports/step/assemblies/E0-ARM_V1.0_Montaj.step`](exports/step/assemblies/E0-ARM_V1.0_Montaj.step) |
| Individual STEP designs | [`exports/step/parts/`](exports/step/parts/) |
| Assembly views | [`previews/assembly/`](previews/assembly/) |
| Individual part views | [`previews/parts/`](previews/parts/) |
| Original file hashes | [`docs/source_sha256.txt`](docs/source_sha256.txt) |

The assembly views include [front](previews/assembly/front.png), [left](previews/assembly/left.png), [right](previews/assembly/right.png), [top](previews/assembly/top.png), [isometric](previews/assembly/iso.png), and [exploded](previews/assembly/exploded.png) views. Close-ups show the [base](previews/assembly/base_mechanism.png), [elbow](previews/assembly/elbow_mechanism.png), and [gripper](previews/assembly/gripper_mechanism.png).

## Mechanical architecture

The native assembly uses **millimetres**. Its manifest defines **15 unique component designs and 16 placed occurrences**: the guide rod appears twice. The structure proceeds from a base plate and housing through a rotating table, shoulder bracket, upper arm, elbow bracket, forearm, wrist bracket, and gripper body. Shoulder, elbow, and wrist pins locate the articulated connections. Two jaws slide on two guide rods in the gripper.

| Motion in the native assembly | Joint type | Recorded limits |
| --- | --- | --- |
| J1 base rotation | Revolute | −170° to +170° |
| J2 shoulder | Revolute | No numeric limit recorded |
| J3 elbow | Revolute | No numeric limit recorded |
| J4 wrist | Revolute | No numeric limit recorded |
| G1 left jaw | Slider | 0 to 30 mm |
| G2 right jaw | Slider | −30 to 0 mm |

The two jaw sliders have a **−1 coupling ratio** in the assembly manifest. Other connections in the assembly are rigid. The `P14*` servo models, `P15*` and `P16*` gears, `P18*` bearing parts, and `P19A` shaft collar are available as separate native designs and STEP exports, but **are not placed in this assembly**. `P03_RevC_Rotating_Table.sc` and `P18A_RevB_Base_Bearing_Carrier.sc` are separate revisions; the native assembly references `P03_Rotating_Table.sc` and contains neither bearing-carrier revision. Thus the assembled STEP and images represent the native assembly as saved, not a proposed integration of every available part.

The STEP files describe geometry. Joint behavior is documented from the native assembly manifest and is not assumed to survive STEP export. No payload, reach, motor performance, wiring, controller, manufacturing tolerance, or validated bill of materials is claimed here.

## Repository layout

```text
*.sc, *.sc.bak             Original SolidCraft designs and backups (untouched)
exports/step/parts/       STEP for every individual .sc part design
exports/step/assemblies/  STEP for the native assembly
previews/assembly/        Orthographic, isometric, exploded, and close-up PNGs
previews/parts/           Isometric PNG for every individual part design
docs/                     Source hashes and export notes
scripts/                  Repeatable export and preview commands
```

## Rebuild

Use SolidCraft **0.51.2** or a compatible CLI build and Python 3:

```bash
python3 scripts/build_portfolio.py
```

The script locates an extracted AppImage at `/tmp/squashfs-root/AppRun`, a SolidCraft AppImage under `~/Applications`, or `solidcraft-cli` on `PATH`. Set `SOLIDCRAFT_CLI` or `SOLIDCRAFT_APPIMAGE` to override discovery. It exports all 30 part designs and the assembly, renders the previews, and writes SHA-256 hashes of the original `.sc` and `.sc.bak` files. Its exploded view instructions are in [`scripts/exploded_view.json`](scripts/exploded_view.json). The original files are read only.

See [export notes](docs/EXPORT_NOTES.md) for verification and remaining manual checks. A license has not been specified; obtain the owner's decision before assigning one.
