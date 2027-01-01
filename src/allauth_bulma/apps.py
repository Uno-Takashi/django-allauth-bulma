from django.apps import AppConfig


class AllauthBulmaConfig(AppConfig):
    name = "allauth_bulma"
    verbose_name = "allauth in Bulma"

    def ready(self) -> None:
        from . import checks  # noqa: F401
