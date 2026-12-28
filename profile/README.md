# Chariot

**Intelligent wheelchair engineering**

Chariot is an engineering project focused on perception, mobility, human-machine interaction and assisted navigation for powered wheelchairs. It develops a modular research platform spanning embedded vehicle control, semantic perception, simulation and human-oriented surround visualization.

## Wheelchair geometry and camera placement

The initial reference is a lightweight folding powered wheelchair with rear-wheel drive, front swivel casters and four externally mounted fisheye cameras.

![Chariot wheelchair concept: front and rear perspectives showing front camera mounts at the armrests and rear camera mounts on the upper backrest supports](assets/chariot-camera-mounting-concept.png)

*Original concept visualization of the proposed camera locations. It is not a photograph of the assembled Chariot or a validated CAD model.*

Front cameras attach to the exterior of the semicircular armrest loops. Rear cameras mount on the outside of the upper backrest support tubes. Each pair is oriented outward to provide overlapping visual sectors; the actual intrinsics, extrinsics and occlusions will be determined by calibration.

![Chariot reference geometry: top and side views, rear-axle coordinate origin, two front cameras at yaw plus/minus 25 degrees and rear cameras at plus/minus 140 degrees, with nominal camera heights and field of view](assets/chariot-geometry.png)

| Reference dimensions | Nominal or estimated value |
|---|---:|
| Overall length × width × height | 1000 × 640 × 960 mm |
| Rear driven wheel diameter | 317.5 mm |
| Front caster diameter | 203.2 mm |
| Wheelbase / rear wheel track | ~540 / ~540 mm |
| Front / rear camera optical-centre height | ~750 / ~950 mm |
| Fisheye horizontal × vertical FOV | 135° × 100.7° nominal |
| Front / rear camera yaw | ±25° / ±140° |
| Camera pitch / roll | −15° / 0° |

The dimensions are preliminary reference values. Wheelbase, track and optical-centre positions are estimated, not measured as-built. The schematic fields of view indicate nominal horizontal directions rather than tested coverage. Actual safety, clearance and traversability require independent validation.

## Engineering approach

- Four-camera perception and geometric fusion on an embedded AI compute platform.
- Real-time vehicle control with defined control ownership and fault behavior.
- Continuous surround visualization, distinct from the metric environment model.
- Simulation, software-in-the-loop, hardware-in-the-loop and staged verification.
- Requirements, architecture, interface contracts and verifiable design decisions before product integration.

## Project organization

[Engineering governance](../ENGINEERING-GOVERNANCE.md) defines the development and review workflow. Chariot's integration, system documentation and agent workflows are being established in dedicated repositories.

Chariot is under development; prototype illustrations and simulated results are not claims of a certified, validated or deployment-ready mobility product.
