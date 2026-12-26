import rerun as rr


def init(save=None):
    rr.init("stupid-vslam", spawn=save is None)
    if save:
        rr.save(save)
    rr.log("world", rr.ViewCoordinates.RIGHT_HAND_Z_UP, static=True)


def set_time(t):
    rr.set_time("time", timestamp=t)


def log_camera(image, K, R_world_cam, t_world_cam):
    h, w = image.shape[:2]
    rr.log("world/camera", rr.Transform3D(translation=t_world_cam, mat3x3=R_world_cam))
    rr.log(
        "world/camera/image",
        rr.Pinhole(
            image_from_camera=K,
            resolution=[w, h],
            camera_xyz=rr.ViewCoordinates.RDF,
            image_plane_distance=1.0,
        ),
        rr.Image(image, color_model="L").compress(),
    )


def log_projections(uv):
    rr.log("world/camera/image/projections", rr.Points2D(uv, radii=3, colors=[0, 255, 0]))


def log_trajectory(positions):
    rr.log("world/trajectory", rr.LineStrips3D([positions], colors=[255, 160, 0]))


def log_map(points):
    rr.log("world/map", rr.Points3D(points, radii=0.05))
