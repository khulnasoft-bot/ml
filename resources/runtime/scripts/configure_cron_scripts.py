#!/usr/bin/python

"""
Configure and run cron scripts
"""

# Enable logging
import logging
import os
import sys
from subprocess import call

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
    stream=sys.stdout,
)

log = logging.getLogger(__name__)

ENV_RESOURCES_PATH = os.getenv("RESOURCES_PATH", "/resources")
SCRIPTS_PATH = os.path.join(ENV_RESOURCES_PATH, "scripts")


def run_script(script_name: str, *script_args: str):
    return call(
        [sys.executable, os.path.join(SCRIPTS_PATH, script_name)] + list(script_args)
    )


# start check xfdesktop leak process
run_script("check_xfdesktop_leak.py", "schedule")

# Conifg Backup

# backup config directly on startup (e.g. ssh key)
run_script("backup_restore_config.py", "backup")

# start backup restore config process
run_script("backup_restore_config.py", "schedule")
