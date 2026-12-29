# Chariot

**Intelligent wheelchair engineering**

Chariot is an engineering project focused on perception, mobility, human-machine interaction and assisted navigation for powered wheelchairs. It develops a modular research platform spanning embedded vehicle control, semantic perception, simulation and human-oriented surround visualization.

## Wheelchair geometry and camera placement

The prototype chair is a lightweight folding powered wheelchair with rear-wheel drive, front swivel casters and four externally mounted fisheye cameras.

![Chariot wheelchair concept: front and rear perspectives showing front camera mounts at the armrests and rear camera mounts on the upper backrest supports](assets/chariot-camera-mounting-concept.png)

*Original concept visualization of the proposed camera locations. It is not a photograph of the assembled Chariot or a validated CAD model. It shows two separate push handles; the real chair has one continuous push bar.*

The front cameras go on the armrest loops, the rear cameras on the back tubes just below the push bar's foam. Each pair is turned outward to provide overlapping visual sectors; the actual intrinsics, extrinsics and occlusions will be determined by calibration.

![Chariot camera mount translations from base_link, the middle of the rear axle, in metres. Plan and side views with the four mount points on the tubes: front at X +0.425, Y plus/minus 0.290, Z +0.500; rear at X -0.005, Y plus/minus 0.210, Z +0.700. Dimensions: rear track 0.565, axle to caster swivel 0.630, overall width 0.640, height 0.960, length about 1.01. A table repeats the mount points with their heights above the floor, 0.659 and 0.859](assets/chariot-geometry.png)

*Drawn from measurements on the real chair. The frame outline (seat, backrest, armrests, joystick) is simplified and not to be measured from.*

| Dimension | Value | Source |
|---|---:|---|
| Overall length × width × height | 1000 × 640 × 960 mm | maker; the outline measures about 1007 mm long |
| Rear driven wheel diameter | 317.5 mm | maker, nominal |
| Front caster diameter | 203.2 mm | maker, nominal |
| Rear wheel track / tyre width | 565 / 60 mm | measured |
| Rear axle to caster swivel axis | 630 mm | measured |
| Rear axle to caster wheel centre, driving forward | 570 mm | measured (60 mm trail) |
| Front / rear camera mount height | 659 / 859 mm | measured, on the tube |
| Front / rear camera yaw | ±25° / ±140° | design decision |
| Camera pitch / roll | −15° / 0° | design decision |
| Fisheye horizontal × vertical FOV | 135° × 100.7° | lens, nominal |

The measured values come from tape and caliper photos, with a stated accuracy of ±20 mm along the chair and ±10 mm sideways and in height; left/right symmetry is assumed. The camera points are **mount points on the tube centrelines, not lens centres**: the holders are still being designed. This is not a calibration. Actual safety, clearance and traversability require independent validation.

The numbers are kept in the chariot-device repository (`geometry/chair-geometry.yaml`), which is the master. The table and [the drawing's script](assets/generate_geometry_diagram.py) repeat them.

## Engineering approach

- Four-camera perception and geometric fusion on an embedded AI compute platform.
- Real-time vehicle control with defined control ownership and fault behavior.
- Continuous surround visualization, distinct from the metric environment model.
- Simulation, software-in-the-loop, hardware-in-the-loop and staged verification.
- Requirements, architecture, interface contracts and verifiable design decisions before product integration.

## Project organization

[Engineering governance](../ENGINEERING-GOVERNANCE.md) defines the development and review workflow. Chariot's integration, system documentation and agent workflows are being established in dedicated repositories.

Chariot is under development; prototype illustrations and simulated results are not claims of a certified, validated or deployment-ready mobility product.
