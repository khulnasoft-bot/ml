#!/usr/bin/python

"""
Test execute code functionality
"""

import logging
import os
import subprocess
import sys

logging.basicConfig(
    stream=sys.stdout,
    format="%(asctime)s : %(levelname)s : %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)


# Wrapper to print out command
def call(command):
    """
    Execute a command and return its exit status.

    Prints the command to standard output before execution.

    Parameters:
        command (list): Command and arguments to execute.

    Returns:
        int: Exit status code from the executed command.
    """
    print("Executing: " + " ".join(command))
    return subprocess.call(command)


ENV_RESOURCES_PATH = os.getenv("RESOURCES_PATH", "/resources")

exit_code = call(
    [
        sys.executable,
        os.path.join(ENV_RESOURCES_PATH, "scripts", "execute_code.py"),
        os.path.join(ENV_RESOURCES_PATH, "tests", "ml-job") + "/",
    ]
)

if exit_code == 0:
    print("Code execution test successfull.")
else:
    print("Code execution test failed.")
