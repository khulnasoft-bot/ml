import argparse
import contextlib
import datetime
import os
import subprocess
import sys
from datetime import timezone

from ml_buildkit import build_utils
from ml_buildkit.helpers import build_docker

import docker

REMOTE_IMAGE_PREFIX = "khulnasoft/"
COMPONENT_NAME = "ml"
FLAG_FLAVOR = "flavor"

ALL_FLAVORS = ["minimal", "light", "full", "gpu"]

# Flavors built from a Dockerfile in a subdirectory instead of the root Dockerfile
FLAVOR_DOCKERFILES = {
    "gpu": "gpu-flavor/Dockerfile",
}

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument(
    "--" + FLAG_FLAVOR,
    help="Flavor (full, light, minimal, gpu) used for docker container",
    default="all",
    choices=["all"] + ALL_FLAVORS,
)

args = build_utils.parse_arguments(argument_parser=parser)

VERSION = str(args.get(build_utils.FLAG_VERSION))
docker_image_prefix = args.get(build_docker.FLAG_DOCKER_IMAGE_PREFIX)

if not docker_image_prefix:
    docker_image_prefix = REMOTE_IMAGE_PREFIX

# Regenerate the root Dockerfile from docker/stages/ before building
dockerfile_generator = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "docker", "build_dockerfile.py"
)
if os.path.exists(dockerfile_generator):
    subprocess.run([sys.executable, dockerfile_generator], check=True)

flavor = str(args[FLAG_FLAVOR]).lower().strip()
flavors = ALL_FLAVORS if flavor == "all" else [flavor]


def docker_image_name_for(flavor_name: str) -> str:
    if flavor_name == "full":
        return COMPONENT_NAME
    return f"{COMPONENT_NAME}-{flavor_name}"


git_rev = "unknown"
with contextlib.suppress(Exception):
    git_rev = (
        subprocess.check_output(["git", "rev-parse", "--short", "HEAD"])
        .decode("ascii")
        .strip()
    )

build_date = datetime.datetime.now(timezone.utc).isoformat("T") + "Z"

if args[build_utils.FLAG_RELEASE]:
    # Bump all versions in some files (once, before releasing any flavor)
    previous_version = build_utils.get_latest_version()
    if previous_version:
        build_utils.replace_in_files(
            previous_version,
            VERSION,
            file_paths=["./README.md", "./deployment/google-cloud-run/Dockerfile"],
            regex=False,
            exit_on_error=True,
        )


for current_flavor in flavors:
    docker_image_name = docker_image_name_for(current_flavor)
    dockerfile = FLAVOR_DOCKERFILES.get(current_flavor)

    if args[build_utils.FLAG_MAKE]:
        if current_flavor == "gpu":
            # GPU flavor builds on top of the locally built full image
            build_args = (
                f" --build-arg ARG_WORKSPACE_BASE_IMAGE={COMPONENT_NAME}:{VERSION}"
                f" --build-arg ARG_WORKSPACE_VERSION={VERSION}"
                f" --build-arg ARG_WORKSPACE_FLAVOR=gpu"
                f" --build-arg ARG_VCS_REF={git_rev}"
                f" --build-arg ARG_BUILD_DATE={build_date}"
            )
        else:
            build_args = (
                f" --build-arg ARG_VCS_REF={git_rev}"
                f" --build-arg ARG_BUILD_DATE={build_date}"
                f" --build-arg ARG_WORKSPACE_FLAVOR={current_flavor}"
                f" --build-arg ARG_WORKSPACE_VERSION={VERSION}"
            )

        completed_process = build_docker.build_docker_image(
            docker_image_name,
            version=VERSION,
            build_args=build_args,
            dockerfile=dockerfile,
            exit_on_error=False,
        )
        if completed_process.returncode > 0:
            build_utils.exit_process(1)

    if args[build_utils.FLAG_TEST]:
        workspace_name = f"workspace-test-{current_flavor}"
        workspace_port = "8080"
        client = docker.from_env(timeout=300)
        container = client.containers.run(
            f"{docker_image_name}:{VERSION}",
            name=workspace_name,
            environment={
                "WORKSPACE_NAME": workspace_name,
                "WORKSPACE_ACCESS_PORT": workspace_port,
            },
            detach=True,
        )

        container.reload()
        container_ip = container.attrs["NetworkSettings"]["Networks"]["bridge"][
            "IPAddress"
        ]

        completed_process = build_utils.run(
            f"docker exec --env WORKSPACE_IP={container_ip} {workspace_name} "
            "pytest '/resources/tests'",
            exit_on_error=False,
        )

        container.remove(force=True)
        if completed_process.returncode > 0:
            build_utils.exit_process(1)

    if args[build_utils.FLAG_RELEASE]:
        build_docker.release_docker_image(
            docker_image_name,
            VERSION,
            docker_image_prefix,
        )
