#!/usr/bin/python

"""
Configure and run tools
"""

# Enable logging
import logging
import os
import subprocess
import sys

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
    stream=sys.stdout,
)

log = logging.getLogger(__name__)

ENV_RESOURCES_PATH = os.getenv("RESOURCES_PATH", "/resources")
ENV_WORKSPACE_HOME = os.getenv("WORKSPACE_HOME", "/workspace")
HOME = os.path.expanduser("~")

DESKTOP_PATH = HOME + "/Desktop"

# Get jupyter token
ENV_AUTHENTICATE_VIA_JUPYTER = os.getenv("AUTHENTICATE_VIA_JUPYTER", "false")

token_parameter = ""
if ENV_AUTHENTICATE_VIA_JUPYTER.lower() == "true":
    # Check if started via Jupyterhub -> JPY_API_TOKEN is set
    ENV_JPY_API_TOKEN = os.getenv("JPY_API_TOKEN", None)
    if ENV_JPY_API_TOKEN:
        token_parameter = "?token=" + ENV_JPY_API_TOKEN
elif ENV_AUTHENTICATE_VIA_JUPYTER and ENV_AUTHENTICATE_VIA_JUPYTER.lower() != "false":
    token_parameter = "?token=" + ENV_AUTHENTICATE_VIA_JUPYTER


def write_desktop_file(path: str, name: str, icon: str, url: str):
    shortcut_metadata = (
        "[Desktop Entry]\nVersion=1.0\nType=Link\nName="
        + name
        + "\nComment=\nCategories=Development;\nIcon="
        + icon
        + "\nURL="
        + url
    )
    with open(path, "w") as f:
        f.write(shortcut_metadata)
    os.chmod(path, 0o755)


# Create Jupyter Shortcut - at runtime since the jupyterhub token is needed
url = "http://localhost:8092" + token_parameter
# create a link on the Desktop to your Jupyter notebook server
write_desktop_file(
    DESKTOP_PATH + "/jupyter.desktop",
    "Jupyter Notebook",
    ENV_RESOURCES_PATH + "/icons/jupyter-icon.png",
    url,
)
# create a link in categories menu to your Jupyter notebook server
write_desktop_file(
    "/usr/share/applications/jupyter.desktop",
    "Jupyter Notebook",
    ENV_RESOURCES_PATH + "/icons/jupyter-icon.png",
    url,
)

# Create Jupyter Lab Shortcut
url = "http://localhost:8092" + "/lab" + token_parameter
# create a link in categories menu to your Jupyter Lab server
write_desktop_file(
    "/usr/share/applications/jupyterlab.desktop",
    "Jupyter Lab",
    ENV_RESOURCES_PATH + "/icons/jupyterlab-icon.png",
    url,
)

# Configure filebrowser - only if database file does not exist yet (e.g. isn't restored)
if not os.path.exists(HOME + "/filebrowser.db"):
    log.info("Initialize filebrowser database.")
    # Init filebrowser configuration - Surpress all output
    subprocess.call(
        [
            "filebrowser",
            "config",
            "init",
            "--database=" + HOME + "/filebrowser.db",
        ],
        stdout=subprocess.DEVNULL,
    )

    # Add admin user
    import random
    import string

    filebrowser_pwd = "".join(random.sample(string.ascii_lowercase, 20))
    log.info("Create filebrowser admin with generated password: " + filebrowser_pwd)
    subprocess.call(
        [
            "filebrowser",
            "users",
            "add",
            "admin",
            filebrowser_pwd,
            "--perm.admin=true",
            "--database=" + HOME + "/filebrowser.db",
        ],
        stdout=subprocess.DEVNULL,
    )

    # Configure filebrowser
    # Port and base url is configured at startup - Surpress all output
    subprocess.call(
        [
            "filebrowser",
            "config",
            "set",
            "--root=/",
            "--auth.method=proxy",
            "--auth.header=X-Token-Header",
            "--branding.files=" + ENV_RESOURCES_PATH + "/filebrowser/",
            "--branding.name=Filebrowser",
            "--branding.disableExternal",
            "--signup=false",
            "--perm.admin=false",
            "--perm.create=false",
            "--perm.delete=false",
            "--perm.download=true",
            "--perm.execute=false",
            "--perm.modify=false",
            "--perm.rename=false",
            "--perm.share=false",
            "--database=" + HOME + "/filebrowser.db",
        ],
        stdout=subprocess.DEVNULL,
    )

# Tools are started via supervisor, see supervisor.conf
