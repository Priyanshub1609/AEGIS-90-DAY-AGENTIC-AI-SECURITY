import config

def start_application():

    config.validate_config(
        config.APP_NAME,
        config.MODEL_NAME,
        config.TIMEOUT
    )

    print("================================")
    print("AEGIS Configuration Engine")
    print("================================")

    print("Application:", config.APP_NAME)
    print("Model:", config.MODEL_NAME)
    print("Debug:", config.DEBUG)
    print("Timeout:", config.TIMEOUT)

    print("Configuration validated successfully!")
    print("AEGIS is ready to start.")


if __name__ == "__main__":
    start_application()