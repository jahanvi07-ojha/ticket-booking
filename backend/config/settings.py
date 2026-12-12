import os

SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-secret-change-me-in-production")
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,testserver").split(",")
DEBUG = os.getenv("DEBUG", "false") == "true"
rINSTALLED_APPS = ["rest_framework"]
MIDDLEWARE = []
ROOT_URLCONF = "config.urls"
USE_TZ = True
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "ticketing")
# Registering with one of these emails grants the admin role.
ADMIN_EMAILS = os.getenv("ADMIN_EMAILS", "admin@example.com").lower().split(",")
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["api.security.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "UNAUTHENTICATED_USER": None,
}
