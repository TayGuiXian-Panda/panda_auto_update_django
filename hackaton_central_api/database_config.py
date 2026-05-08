DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "hackaton_central",
        "USER": "root",  # or your MySQL username
        "PASSWORD": "",
        "HOST": "127.0.0.1",  # localhost
        "PORT": "3306",  # default MySQL port
        "OPTIONS": {
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
