#!/usr/bin/python

"""
Configure and run tools
"""

import os
import shutil
import sys
from subprocess import call

# Enable logging
from workspace_utils import get_secret, log

log.info("Start Workspace")

# Generate internal auth token for defense-in-depth
internal_token = get_secret("WORKSPACE_INTERNAL_AUTH_TOKEN")
if not internal_token:
    import uuid

    internal_token = str(uuid.uuid4())
    log.info("Generating internal auth token for service hardening.")

os.environ["WORKSPACE_INTERNAL_AUTH_TOKEN"] = internal_token

ENV_RESOURCES_PATH = os.getenv("RESOURCES_PATH", "/resources")
SCRIPTS_PATH = os.path.join(ENV_RESOURCES_PATH, "scripts")


def run_script(script_name: str, *script_args: str):
    return call(
        [sys.executable, os.path.join(SCRIPTS_PATH, script_name)] + list(script_args)
    )


# Include tutorials
WORKSPACE_HOME = os.getenv("WORKSPACE_HOME", "/workspace")
INCLUDE_TUTORIALS = os.getenv("INCLUDE_TUTORIALS", "true")

# Only copy all content of tutorial folder to workspace folder if it is initialy empty
if (
    INCLUDE_TUTORIALS.lower() == "true"
    and os.path.exists(WORKSPACE_HOME)
    and len(os.listdir(WORKSPACE_HOME)) == 0
):
    log.info("Copy tutorials to /workspace folder")

    # Copy all files within tutorials folder in resources to workspace home
    shutil.copytree(
        os.path.join(ENV_RESOURCES_PATH, "tutorials"),
        WORKSPACE_HOME,
        dirs_exist_ok=True,
    )

# restore config on startup - if CONFIG_BACKUP_ENABLED
# it needs to run before other configuration
run_script("backup_restore_config.py", "restore")

log.info("Configure ssh service")
run_script("configure_ssh.py")

log.info("Configure nginx service")
run_script("configure_nginx.py")

log.info("Configure tools")
run_script("configure_tools.py")

log.info("Configure cron scripts")
run_script("configure_cron_scripts.py")

log.info("Configure and run custom scripts")
run_script("run_custom_scripts.py")

startup_custom_script = os.path.join(WORKSPACE_HOME, "on_startup.sh")
if os.path.exists(startup_custom_script):
    log.info("Run on_startup.sh user script from workspace folder")
    # run startup script from workspace folder - can be used to
    # run installation routines on workspace updates
    call(["/bin/bash", startup_custom_script])

# Run supervisor process - main container process
call(["supervisord", "-n", "-c", "/etc/supervisor/supervisord.conf"])
