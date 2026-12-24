# Design tools

Scripts from the design phase, kept as they were written: terse, with French comments. Paths
were changed to a `build/` folder at the repository root after their last run, so **they have
not been run again since**. Run them from the root and copy their inputs to `build/` first.

| Folder | What |
| --- | --- |
| `mechanical-checks` | Assembly order, screws, balance, finger access and cable routes |
| `camera-ribbon` | Path of the camera ribbon through the neck |
| `thermal` | Temperature estimates |
| `assembly-video` | Rendering of the assembly videos |

Python with numpy, scipy, trimesh, manifold3d, shapely and numba is needed.
