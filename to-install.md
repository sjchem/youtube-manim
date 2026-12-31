Manim install
sudo apt update && sudo apt install -y \
  libcairo2-dev \
  libpango1.0-dev \
  pkg-config \
  python3-dev \
  ffmpeg \
  texlive-latex-base \
  texlive-fonts-recommended \
  texlive-latex-extra \
  cm-super


then
pip install --upgrade pip


pip install manim

for render of the project

```bash
cd Psifield/electricity-psifield
pip install -r requirements.txt
manim -pql manim_scenes/scene_01_switch.py Scene01Switch
```

Use -pqh for 1080p.
