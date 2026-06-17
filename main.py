import asyncio
from typing import Any, Optional

from dependency_injector import containers, providers, resources
from dependency_injector.resources import T


class ResourceAsync(resources.AsyncResource):

    async def init(self, *args: Any, **kwargs: Any) -> Optional[T]:
        print("async init start")
        await asyncio.sleep(1)
        print("async init end")
        return 1

    async def shutdown(self, resource: Optional[T]) -> None:
        print("async shutdown start")
        await asyncio.sleep(1)
        print("async shutdown end")

class ResourceSync(resources.Resource):
    def __init__(self, _async: ResourceAsync) -> None:
        super().__init__()

    def init(self, *args: Any, **kwargs: Any) -> Optional[T]:
        print("sync init")
        return 1

    def shutdown(self, resource: Optional[T]) -> None:
        print("sync shutdown")


class Container(containers.DeclarativeContainer):
    _async = providers.Resource(ResourceAsync)
    _sync = providers.Resource(ResourceSync, _async=_async)


async def main():
    container = Container()

    await container.init_resources()

    print("waiting 5 seconds...")
    await asyncio.sleep(5)
    print("done")

    await container.shutdown_resources()


if __name__ == "__main__":
    asyncio.run(main())
