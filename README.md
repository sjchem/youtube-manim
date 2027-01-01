# YouTube Manim

Manim source for educational YouTube videos on mathematics, physics, and chemistry. Each project folder contains its scenes, supporting assets, and its own render instructions. Many also include narration scripts and chapter timings.

## Find a video project

| Folder | Contents |
| --- | --- |
| [2027](2027) | Video projects from 2027, including [The Schrödinger Equation](2027/schordinger-equation/README.md). |
| [2026](2026) | Video projects from 2026, including [The Photoelectric Effect](2026/photoelectric-effect/README.md), [Fourier Series](2026/fourier-series/README.md), and [Electrochemistry](2026/electrochemistry-1/README.md). |
| [Psifield](Psifield) | PsiField documentaries on [electricity](Psifield/electricity-psifield/README.md), [the Higgs boson](Psifield/higgsboson-psifield/README.md), [the photoelectric effect](Psifield/photoelectriceffect-psifield/README.md), [quantum fields](Psifield/quantumfield-psifield/README.md), and [Schrödinger’s equation](Psifield/schordinger-equation-psifield/README.md). |
| [themes](themes) | Shared palettes and backgrounds used by the projects. Keep each project inside the checkout so it can find this folder. |

## Install

### 1. Install system dependencies

Use **Python 3.12** for the setup below. Install Git, FFmpeg for the repository's media tools, a LaTeX distribution with `latex` and `dvisvgm` for equations, and the Lato font for the render examples.

On **Ubuntu or Debian**, install the native libraries, tools, and font through your package manager.

```bash
sudo apt update
sudo apt install git ffmpeg build-essential pkg-config python3-dev python3-venv \
  libcairo2-dev libpango1.0-dev texlive-latex-base texlive-latex-recommended \
  texlive-latex-extra texlive-fonts-recommended dvisvgm cm-super fonts-lato
```

On **macOS**, install Cairo, Pango, pkg-config, and FFmpeg with Homebrew. Use MacTeX for LaTeX and install Lato through Font Book. On **Windows**, install FFmpeg and add it to `PATH`, install a TeX distribution such as MiKTeX, and install Lato. Follow the platform-specific setup where needed. [Manim Community installation guide](https://docs.manim.community/en/stable/installation.html)

### 2. Clone and create a virtual environment

```bash
git clone https://github.com/sjchem/youtube-manim.git
cd youtube-manim
```

#### Linux and macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you use pyenv, the repository's [.python-version](.python-version) names the author's `youtube` environment. To create your own environment, select your installed Python 3.12 release with `pyenv shell` before running the virtual-environment command.

### 3. Install Python packages

From the repository root, with the environment activated:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install --no-deps manim-themes==0.1.3
python -m manim --version
```

The root [requirements.txt](requirements.txt) installs Manim Community 0.22, the common scientific and image packages, and Requests for the shared theme. The shared theme is installed separately because its package metadata requires Manim 0.19. The render examples use the theme with Manim 0.22. [Manim Community 0.22.1](https://pypi.org/project/manim/0.22.1/) · [Manim Themes](https://manim-themes.readthedocs.io/en/latest/)

Use the project README and its requirements file for any extra packages, fonts, or renderer versions. For example, Fourier Series uses Matplotlib and Molecular Orbital Theory uses scikit-image. If a project pins a different Manim version or uses ManimGL, give it a separate environment. For a themed project that needs Manim CE 0.20 or newer, install its listed Manim version, extra packages, and Requests first, then use the separate `manim-themes` command above.

## Render a video

Run a scene from its project folder so the paths to its assets and Python modules resolve correctly. The following commands start at the repository root with the virtual environment activated.

```bash
cd 2026/photoelectric-effect
python main.py list
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_too_early.py Scene01TooEarly
```

To render that scene at 2560 × 1440 and 30 fps, run this from the same project folder.

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_too_early.py Scene01TooEarly
```

For a PsiField example, start from the repository root again.

```bash
cd Psifield/electricity-psifield
python main.py list
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_switch.py Scene01Switch
```

Manim prints the output path after a render. The direct commands above write MP4s beneath the project's `media/videos/` directory. Project READMEs list the available scene classes, batch renders, and any combined-film command. If the project includes narration, look in `assets/narration/` for the text and follow its README to supply recorded audio.

## Check your setup

- Use `python -m manim --version` to confirm that the active environment has Manim Community installed.
- If an equation fails to render, check that `latex --version` and `dvisvgm --version` both work in your terminal.
- If a media utility fails, check `ffmpeg -version` and `ffprobe -version`.
- If a scene cannot find an asset, run the command from the project directory and keep the shared [themes folder](themes) in the checkout.

For help with render options, see [Manim’s configuration guide](https://docs.manim.community/en/stable/guides/configuration.html).

## Contributing

Issues and pull requests are welcome. Include the project path, scene name, and render command when reporting a problem.

## License

This project is provided as-is for educational and entertainment purposes.
