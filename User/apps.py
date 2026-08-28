from django.apps import AppConfig


class UserConfig(AppConfig):
    name = 'User'

    # App startup must stay side-effect free. The previous implementation
    # queried the database and sent email while Django was importing apps,
    # which also affected migrations, tests, and management commands.
