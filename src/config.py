import yaml


def read_config(path) -> dict[str, str | bool]:
    with open(path) as stream:
        try:
            config = yaml.safe_load(stream)
        except yaml.YAMLError as exc:
            print(exc)

    return config
