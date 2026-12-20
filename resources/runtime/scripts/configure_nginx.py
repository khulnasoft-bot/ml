#!/usr/bin/python

"""
Configure and start nginx service
"""

import os
import subprocess
import sys
from urllib.parse import quote, unquote

# Enable logging
sys.path.append(os.path.join(os.path.dirname(__file__), "."))
from workspace_utils import log

ENV_RESOURCES_PATH = os.getenv("RESOURCES_PATH", "/resources")

# Basic Auth

ENV_NAME_SERVICE_USER = "WORKSPACE_AUTH_USER"
ENV_NAME_SERVICE_PASSWORD = "WORKSPACE_AUTH_PASSWORD"
ENV_SERVICE_USER = None
ENV_SERVICE_PASSWORD = None

if ENV_NAME_SERVICE_USER in os.environ:
    ENV_SERVICE_USER = os.environ[ENV_NAME_SERVICE_USER]
if ENV_NAME_SERVICE_PASSWORD in os.environ:
    ENV_SERVICE_PASSWORD = os.environ[ENV_NAME_SERVICE_PASSWORD]

NGINX_FILE = "/etc/nginx/nginx.conf"


def sed_inplace(expression: str, *extra_args: str):
    return subprocess.call(["sed", "-i", *extra_args, expression, NGINX_FILE])


# Replace base url placeholders with actual base url -> should
decoded_base_url = unquote(os.getenv("WORKSPACE_BASE_URL", "").rstrip("/"))
sed_inplace("s@{WORKSPACE_BASE_URL_DECODED}@" + decoded_base_url + "@g")
# Set url escaped url
encoded_base_url = quote(decoded_base_url, safe="/%")
sed_inplace("s@{WORKSPACE_BASE_URL_ENCODED}@" + encoded_base_url + "@g")

# Activate or deactivate jupyter based authentication for tooling
sed_inplace(
    "s@{AUTHENTICATE_VIA_JUPYTER}@"
    + os.getenv("AUTHENTICATE_VIA_JUPYTER", "false").lower().strip()
    + "@g"
)

sed_inplace(
    "s@{SHARED_LINKS_ENABLED}@"
    + os.getenv("SHARED_LINKS_ENABLED", "false").lower().strip()
    + "@g"
)

sed_inplace(
    "s@{WORKSPACE_INTERNAL_AUTH_TOKEN}@"
    + os.getenv("WORKSPACE_INTERNAL_AUTH_TOKEN", "")
    + "@g"
)

# Set Nginx log format
nginx_log_format = "my_upstream"
if os.getenv("WORKSPACE_LOG_JSON", "false").lower() == "true":
    nginx_log_format = "json_combined"
sed_inplace("s@{NGINX_LOG_FORMAT}@" + nginx_log_format + "@g")

# Replace key hash with actual sha1 hash of key
try:
    with open(os.path.expanduser("~") + "/.ssh/id_ed25519", "r") as f:
        private_key = f.read()

    import hashlib

    key_hasher = hashlib.sha1()
    key_hasher.update(str.encode(str(private_key).lower().strip()))
    key_hash = key_hasher.hexdigest()

    sed_inplace("s@{KEY_HASH}@" + str(key_hash) + "@g")
except Exception:
    log.error("Error creating ssh key hash for nginx.", exc_info=True)

# PREPARE SSL SERVING
ENV_NAME_SERVICE_SSL_ENABLED = "WORKSPACE_SSL_ENABLED"
if ENV_NAME_SERVICE_SSL_ENABLED in os.environ and (
    os.environ[ENV_NAME_SERVICE_SSL_ENABLED].lower() in ("true", "on", "1")
):
    ENV_SSL_RESOURCES_PATH = os.getenv("SSL_RESOURCES_PATH", "/resources/ssl")

    sed_inplace(
        "s@#ssl_certificate_key@ssl_certificate_key "
        + ENV_SSL_RESOURCES_PATH
        + "/cert.key;@g"
    )
    sed_inplace(
        "s@#ssl_certificate@ssl_certificate " + ENV_SSL_RESOURCES_PATH + "/cert.crt;@g"
    )
    # activate ssl in listen
    sed_inplace("s/listen ([0-9]+);/listen \\1 ssl;/g", "-r")

    # create / copy certificates -> only if SSL is enabled
    subprocess.call([ENV_RESOURCES_PATH + "/scripts/setup-certs.sh"])

###

# PREPARE BASIC AUTH
# Basic Auth enablment is important for a standalone workspace deployment, as there the
# /tools path is not protected by Jupyter's token!
if ENV_SERVICE_USER and ENV_SERVICE_PASSWORD:
    sed_inplace("s/#auth_basic /auth_basic /g")
    sed_inplace("s/#auth_basic_user_file/auth_basic_user_file/g")

    # create basic auth user
    subprocess.run(
        ["htpasswd", "-b", "-i", "-c", "/etc/nginx/.htpasswd", ENV_SERVICE_USER],
        input=ENV_SERVICE_PASSWORD + "\n",
        text=True,
    )
###
