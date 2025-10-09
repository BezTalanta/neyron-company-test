# ruff: noqa: T201
from argparse import ArgumentParser
from typing import Optional
from uuid import uuid4

from jwt import encode

from src.config.settings import main_settings


def main(required_client_guid: Optional[str] = None) -> str:
    guid = required_client_guid if required_client_guid else str(uuid4())

    print(f"{guid=}", end="\n\n")

    payload = {
        "sub": guid
    }
    return encode(payload=payload, key=main_settings.SECRET_FOR_JWT, algorithm="HS256")


if __name__ == "__main__":
    arg_parser = ArgumentParser()
    arg_parser.add_argument("--guid", default=None)
    args = arg_parser.parse_args()

    print(main(required_client_guid=args.guid))
