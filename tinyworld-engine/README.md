# TinyWorld Engine

I produce [Tiny World in 2 Minutes](https://tinyworldin2.com/) and lead the development of its private 3D animation engine. I choose the questions, set the visual and technical requirements, and review each film. AI assists with planning, coding and testing.

## How can a 60 mm modelling error change zero pixels?

In a controlled railway switch test, a deliberately raised section of track overlapped the wheel by **60 mm**. The wheel hid the error from the camera. Every pixel in the affected frame matched the correct render, but the geometry check caught the overlap.

![The camera view stays fixed while the cross-section reveals a raised section of rail overlapping the wheel tread by up to 60 mm.](media/wheel.gif)

*Simplified 2D demonstration. The wheel’s raised rim, or flange, faces the camera in this example and hides the contact area. The right panel shows a slice through the rolling surface behind it.*

### Try the example

Save [contact_demo.py](contact_demo.py) and run `python3 contact_demo.py` with Python 3.8 or later. It uses only the standard library.

The script compares each side view with a reference image, then measures the overlap directly from the two shapes. A final check removes the flange to confirm that the camera can see the difference once the obstruction is gone.

| Height of the raised section | Changed pixels | Measured overlap |
| ---: | ---: | ---: |
| 0 mm | 0 | 0 mm |
| 30 mm | 0 | 30 mm |
| 60 mm | 0 | 60 mm |

This example uses synthetic dimensions. The engine source, production models and original test scenes remain private.

## How the engine works

Blender supplies the meshes. Python coordinates the shots, and a C++20 renderer evaluates the scene on a shared timeline. FFmpeg assembles the frames and audio. A separate check examines key relationships in the scene, such as where a wheel meets a rail.

I review the same scene twice. First I check whether the wheel meets the rail correctly. Then I watch the sequence on mute. Can I tell **why the train turns** before it reaches the fork?

**Internal validation · v1.0.2**  
All 50 regression tests passed. Five technical renders covered 4,320 frames, including a two-minute test at 1280 × 720 and 24 fps. These figures describe the test suite. Individual films follow their own production and review process.

## Films from the series

<p>
  <a href="https://www.youtube.com/watch?v=NpadFD8ZGVI"><img src="media/arch-bridge.webp" width="32%" alt="Watch an orange truck cross a stone arch bridge"></a>
  <a href="https://www.youtube.com/watch?v=x8-yGlksYsk"><img src="media/railway-switch.webp" width="32%" alt="Watch one train take two routes through a railway switch"></a>
  <a href="https://www.youtube.com/watch?v=qYyfN-pGxAA"><img src="media/aral-sea.webp" width="32%" alt="Watch the story of the stranded boats of the Aral Sea"></a>
</p>

- [What Holds Up an Arch Bridge?](https://www.youtube.com/watch?v=NpadFD8ZGVI) Watch the wooden support drop away under 21 stones.
- [How Does a Train Switch Tracks?](https://www.youtube.com/watch?v=x8-yGlksYsk) Pick the bridge or the tunnel before the train moves.
- [Why Are There Fishing Boats in the Desert?](https://www.youtube.com/watch?v=qYyfN-pGxAA) Keep an eye on the striped beacon as the shoreline recedes.

[Winston Liang](https://github.com/wtbrissy) · [Film library](https://tinyworldin2.com/) · [YouTube](https://www.youtube.com/@TinyWorldIn2Minutes)
