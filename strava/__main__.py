import sys
import logging

from typing import Callable

from dependency_injector.wiring import Provide, inject

from strava.container import Container

@inject
def main() -> None:
    pass

if __name__ == "__main__":

    container = Container()
    container.init_resources()
    container.wire(modules=[__name__])

    # logging
    args = sys.argv
    # remove the module name
    # args.pop(0)
    # path = args.pop(0)

    main()