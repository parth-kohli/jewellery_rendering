import random
def sample():
    return {
        "camera_angle": random.uniform(0, 360),
        "camera_dist": random.uniform(2, 4),
        "light_x": random.uniform(-3, 3),
        "light_y": random.uniform(-3, 3),
        "light_z": random.uniform(2, 5),
        "light_intensity": random.uniform(300, 2000),
        "roughness": random.uniform(0.05, 0.4)
    }
