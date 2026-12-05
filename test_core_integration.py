from robot_core import learned_pick_and_place_simulator as sim


def main():
    print("Robot core imported successfully!")

    print("Environment width:", sim.WIDTH)
    print("Environment height:", sim.HEIGHT)

    print("Drop zone:", sim.DROP_ZONE)
    print("Model path:", sim.MODEL_PATH)

    print("Model exists:", sim.MODEL_PATH.exists())

    controller = sim.Controller()

    print("Controller initialized successfully!")


if __name__ == "__main__":
    main()