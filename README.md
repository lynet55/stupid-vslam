# stupid-vslam

```sh
uv sync
```

## Data

KITTI raw `2011_09_26_drive_0046_extract`, left grayscale camera and IMU/GPS only, in the original layout and unmodified: 131 images at 10 Hz (1392x512, distorted), 1345 IMU samples at 100 Hz, 13 s, about 50 m.

- `calib_cam_to_cam.txt`: use `K_00` and `D_00` (k1 k2 p1 p2 k3). The `*_rect_*` entries are for the rectified images, which are not included.
- `T_cam_imu = calib_velo_to_cam @ calib_imu_to_velo`
- `oxts/data/*.txt`: fields are in `dataformat.txt`. `ax ay az wx wy wz` are the IMU, gravity included. `lat lon alt roll pitch yaw` are the GPS/INS ground truth.
- `t_imu ≈ t_image + 0.05 s`, estimated by comparing gyro and image rotation. The first two images are earlier than the first IMU sample.

[KITTI](https://www.cvlibs.net/datasets/kitti/) (Geiger et al., IJRR 2013), CC BY-NC-SA 3.0.

## Viewer

```python
import viewer

viewer.init()
viewer.set_time(t)                       # datetime64 or seconds
viewer.log_camera(image, K, R_world_cam, t_world_cam)
viewer.log_projections(uv)               # Nx2 pixels
viewer.log_trajectory(positions)         # Mx3
viewer.log_map(points)                   # Nx3
```
