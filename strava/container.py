from dependency_injector import containers, providers

from strava.services.strava_service import StravaService
class Container(containers.DeclarativeContainer):

    config = providers.Configuration()

    strava_service = providers.Singleton(
        StravaService,
        config.strava,
        config.cache_file
    )