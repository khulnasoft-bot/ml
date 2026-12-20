<h1 align="center">
    <a href="https://github.com/khulnasoft/ml" title="ML Workspace Home">
    <img width=50% alt="" src="https://github.com/khulnasoft/ml/raw/main/docs/images/ml-workspace-logo.png"> </a>
    <br>
</h1>

<p align="center">
    <strong>All-in-one web-based development environment for machine learning</strong>
</p>

<p align="center">
    <a href="https://hub.docker.com/r/khulnasoft/ml" title="Docker Image Version"><img src="https://img.shields.io/docker/v/khulnasoft/ml?color=blue&sort=semver"></a>
    <a href="https://hub.docker.com/r/khulnasoft/ml" title="Docker Pulls"><img src="https://img.shields.io/docker/pulls/khulnasoft/ml.svg?color=blue"></a>
    <a href="https://hub.docker.com/r/khulnasoft/ml" title="Docker Image Size"><img src="https://img.shields.io/docker/image-size/khulnasoft/ml?color=blue&sort=semver"></a>
    <a href="https://gitter.im/khulnasoft/ml" title="Chat on Gitter"><img src="https://badges.gitter.im/khulnasoft/ml.svg"></a>
    <a href="https://khulnasoft.substack.com/subscribe" title="Subscribe to newsletter"><img src="http://bit.ly/2Md9rxM"></a>
    <a href="https://twitter.com/khulnasoft" title="Follow on Twitter"><img src="https://img.shields.io/twitter/follow/khulnasoft.svg?style=social&label=Follow"></a>
</p>

<p align="center">
  <a href="#getting-started">Getting Started</a> •
  <a href="docs/features.md">Features & Screenshots</a> •
  <a href="#support">Support</a> •
  <a href="https://github.com/khulnasoft/ml/issues/new?labels=bug&template=01_bug-report.md">Report a Bug</a> •
  <a href="docs/faq.md">FAQ</a> •
  <a href="docs/known-issues.md">Known Issues</a> •
  <a href="#contribution">Contribution</a>
</p>

The ML workspace is an all-in-one web-based IDE specialized for machine learning and data science. It is simple to deploy and gets you started within minutes to productively built ML solutions on your own machines. This workspace is the ultimate tool for developers preloaded with a variety of popular data science libraries (e.g., Tensorflow, PyTorch, Keras, Sklearn) and dev tools (e.g., Jupyter, VS Code, Tensorboard) perfectly configured, optimized, and integrated.

## Highlights

- 💫&nbsp; Jupyter, JupyterLab, and Visual Studio Code web-based IDEs.
- 🗃&nbsp; Pre-installed with many popular data science libraries & tools.
- 🖥&nbsp; Full Linux desktop GUI accessible via web browser.
- 🔀&nbsp; Seamless Git integration optimized for notebooks.
- 📈&nbsp; Integrated hardware & training monitoring via Tensorboard & Netdata.
- 🚪&nbsp; Access from anywhere via Web, SSH, or VNC under a single port.
- 🎛&nbsp; Usable as remote kernel (Jupyter) or remote machine (VS Code) via SSH.
- 🐳&nbsp; Easy to deploy on Mac, Linux, and Windows via Docker.

<br>

## Getting Started


<p>
<a href="https://labs.play-with-docker.com/?stack=https://raw.githubusercontent.com/khulnasoft/ml/main/deployment/play-with-docker/docker-compose.yml" title="Docker Image Metadata" target="_blank"><img src="https://cdn.rawgit.com/play-with-docker/stacks/cff22438/assets/images/button.png" alt="Try in PWD" width="100px"></a>
</p>

### Prerequisites

The workspace requires **Docker** to be installed on your machine ([📖 Installation Guide](https://docs.docker.com/install/#supported-platforms)).

### Start single instance

Deploying a single workspace instance is as simple as:

```bash
docker run -p 8080:8080 khulnasoft/ml:0.13.2
```

Voilà, that was easy! Now, Docker will pull the latest workspace image to your machine. This may take a few minutes, depending on your internet speed. Once the workspace is started, you can access it via http://localhost:8080.

> _If started on another machine or with a different port, make sure to use the machine's IP/DNS and/or the exposed port._

To deploy a single instance for productive usage, we recommend to apply at least the following options:

```bash
docker run -d \
    -p 8080:8080 \
    --name "ml" \
    -v "${PWD}:/workspace" \
    --env AUTHENTICATE_VIA_JUPYTER="mytoken" \
    --shm-size 512m \
    --restart always \
    khulnasoft/ml:0.13.2
```

This command runs the container in background (`-d`), mounts your current working directory into the `/workspace` folder (`-v`), secures the workspace via a provided token (`--env AUTHENTICATE_VIA_JUPYTER`), provides 512MB of shared memory (`--shm-size`) to prevent unexpected crashes (see [known issues](docs/known-issues.md)), and keeps the container running even on system restarts (`--restart always`). You can find additional options for docker run [here](https://docs.docker.com/engine/reference/commandline/run/) and workspace configuration options in the [getting started guide](docs/getting-started.md#configuration-options).

For additional options such as configuration options, authentication, SSL/HTTPS, workspace flavors, and multi-user setups, see the [full getting started guide](docs/getting-started.md).

---

<br>

## Documentation

- [Getting Started](docs/getting-started.md) - installation, configuration, authentication, flavors
- [Features](docs/features.md) - all built-in tools and integrations
- [FAQ](docs/faq.md) - customization, updates, and common questions
- [Known Issues](docs/known-issues.md) - current limitations and workarounds

---

<br>

## Support


This project is maintained by [Benjamin Räthlein](https://twitter.com/raethlein), [Lukas Masuch](https://twitter.com/LukasMasuch), and [Jan Kalkan](https://www.linkedin.com/in/jan-kalkan-b5390284/). Please understand that we won't be able to provide individual support via email. We also believe that help is much more valuable if it's shared publicly so that more people can benefit from it.

| Type                     | Channel                                              |
| ------------------------ | ------------------------------------------------------ |
| 🚨&nbsp; **Bug Reports**       | <a href="https://github.com/khulnasoft/ml/issues?utf8=%E2%9C%93&q=is%3Aopen+is%3Aissue+label%3Abug+sort%3Areactions-%2B1-desc+" title="Open Bug Report"><img src="https://img.shields.io/github/issues/khulnasoft/ml/bug.svg"></a>                                  |
| 🎁&nbsp; **Feature Requests**  | <a href="https://github.com/khulnasoft/ml/issues?q=is%3Aopen+is%3Aissue+label%3Afeature+sort%3Areactions-%2B1-desc" title="Open Feature Request"><img src="https://img.shields.io/github/issues/khulnasoft/ml/feature.svg?label=feature%20request"></a>                                 |
| 👩‍💻&nbsp; **Usage Questions**   |  <a href="https://github.com/khulnasoft/ml/issues?q=is%3Aopen+is%3Aissue+label%3Asupport+sort%3Areactions-%2B1-desc" title="Open Support Request"> <img src="https://img.shields.io/github/issues/khulnasoft/ml/support.svg?label=support%20request"></a> <a href="https://stackoverflow.com/questions/tagged/khulnasoft" title="Open Question on Stackoverflow"> <img src="https://img.shields.io/badge/stackoverflow-khulnasoft-orange.svg"></a> <a href="https://gitter.im/khulnasoft/ml" title="Chat on Gitter"><img src="https://badges.gitter.im/khulnasoft/ml.svg"></a> |
| 📢&nbsp; **Announcements** | <a href="https://gitter.im/khulnasoft/ml" title="Chat on Gitter"><img src="https://badges.gitter.im/khulnasoft/ml.svg"></a> <a href="https://khulnasoft.substack.com/subscribe" title="Subscribe for updates"><img src="http://bit.ly/2Md9rxM"></a> <a href="https://twitter.com/khulnasoft" title="KhulnaSoft DevOps on Twitter"><img src="https://img.shields.io/twitter/follow/khulnasoft.svg?style=social&label=Follow"> |
| ❓&nbsp; **Other Requests** | <a href="mailto:team@khulnasoft.org" title="Email KhulnaSoft DevOps Team"><img src="https://img.shields.io/badge/email-KhulnaSoft DevOps-green?logo=mail.ru&logoColor=white"></a> |

---

<br>

## Contribution


- Pull requests are encouraged and always welcome. Read our [contribution guidelines](https://github.com/khulnasoft/ml/tree/main/CONTRIBUTING.md) and check out [help-wanted](https://github.com/khulnasoft/ml/issues?utf8=%E2%9C%93&q=is%3Aopen+is%3Aissue+label%3A"help+wanted"+sort%3Areactions-%2B1-desc+) issues.
- Submit Github issues for any [feature request and enhancement](https://github.com/khulnasoft/ml/issues/new?assignees=&labels=feature&template=02_feature-request.md&title=), [bugs](https://github.com/khulnasoft/ml/issues/new?assignees=&labels=bug&template=01_bug-report.md&title=), or [documentation](https://github.com/khulnasoft/ml/issues/new?assignees=&labels=documentation&template=03_documentation.md&title=) problems.
- By participating in this project, you agree to abide by its [Code of Conduct](https://github.com/khulnasoft/ml/blob/main/.github/CODE_OF_CONDUCT.md).
- The [development section](#development) below contains information on how to build and test the project after you have implemented some changes.

---

<br>

## Development

> _**Requirements**: [Docker](https://docs.docker.com/get-docker/) and [Act](https://github.com/nektos/act#installation) are required to be installed on your machine to execute the build process._

To simplify the process of building this project from scratch, we provide build-scripts - based on [ml-buildkit](https://github.com/khulnasoft/ml-buildkit) - that run all necessary steps (build, test, and release) within a containerized environment. To build and test your changes, execute the following command in the project root folder:

```bash
act -b -j build
```

Under the hood it uses the build.py files in this repo based on the [ml-buildkit library](https://github.com/khulnasoft/ml-buildkit). So, if you want to build it locally, you can also execute this command in the project root folder to build the docker container:

```bash
python build.py --make
```

For additional script options:

```bash
python build.py --help
```

Refer to our [contribution guides](https://github.com/khulnasoft/ml/blob/main/CONTRIBUTING.md#development-instructions) for more detailed information on our build scripts and development process.

---

Licensed **Apache 2.0**. Created and maintained with ❤️&nbsp; by developers from Khulnasoft.
