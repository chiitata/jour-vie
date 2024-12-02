import os
from pathlib import Path

import dj_database_url

from .utils import split_to_list, strtobool

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.getenv("SECRET_KEY")

DEBUG = strtobool(os.getenv("DEBUG", "n"))

ALLOWED_HOSTS = split_to_list(os.getenv("ALLOWED_HOSTS", ""))

# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "pipeline",
    # "tag登録機能を実装するためのパッケージ"
    "dal",  # 必須: Django Autocomplete Light
    "dal_select2",  # 必須: Select2用ウィジェット
    "jour_vie_base",
    # "accounts.apps.AccountsConfig",
    "accounts",
    # 投稿日時を「何日前」みたいに表すために使うやつ
    "django.contrib.humanize",
]

AUTH_USER_MODEL = "accounts.CustomUser"

MIDDLEWARE = [
    # "jour_vie.middleware.HealthCheckMiddleware",  # required for ALB health check
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "jour_vie.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "jour_vie.wsgi.application"

# Database

DATABASES = {
    "default": dj_database_url.config(default="sqlite:///db.sqlite3"),
}

# Authentication

PASSWORD_HASHERS = [
    "jour_vie.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Internationalization

LANGUAGE_CODE = "ja"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

STATICFILES_FINDERS = [
    "django.contrib.staticfiles.finders.FileSystemFinder",
    "django.contrib.staticfiles.finders.AppDirectoriesFinder",
    "pipeline.finders.PipelineFinder",
]

# User-uploaded files

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

# Default primary key field type

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Email

EMAIL_BACKEND = os.getenv("EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend")

EMAIL_HOST = os.getenv("EMAIL_HOST", "")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "25"))
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = strtobool(os.getenv("EMAIL_USE_TLS", "n")) or EMAIL_PORT == 587
EMAIL_USE_SSL = strtobool(os.getenv("EMAIL_USE_SSL", "n")) or EMAIL_PORT == 465

DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "no-reply@example.com")

# Logging

SERVER_EMAIL = os.getenv("SERVER_EMAIL", DEFAULT_FROM_EMAIL)

ADMINS = list(
    zip(
        split_to_list(os.getenv("ADMIN_NAMES", "")),
        split_to_list(os.getenv("ADMIN_EMAILS", "")),
        strict=True,
    )
)

# django-pipeline (https://django-pipeline.readthedocs.io/en/stable/configuration.html)

PIPELINE = {
    "COMPILERS": [
        "pipeline.compilers.sass.SASSCompiler",
    ],
    "SASS_BINARY": "npx sass",
    "SASS_ARGUMENTS": "--style=compressed",
    "CSS_COMPRESSOR": "pipeline.compressors.NoopCompressor",
    "JS_COMPRESSOR": "pipeline.compressors.terser.TerserCompressor",
    "TERSER_BINARY": "npx terser",
    "TERSER_ARGUMENTS": "--compress --mangle",
    "STYLESHEETS": {
        # "style": {
        #     "source_filenames": [
        #         "app_name/css/style.scss",
        #     ],
        #     "output_filename": "app_name/css/style.css",
        # },
    },
    "JAVASCRIPT": {},
}


# session　視聴回数を受け取らない時間みたいなものらしい、うまく使えないby yuto0oこれは1時間
# SESSION_COOKIE_AGE = 3600
