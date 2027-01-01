# pasang.sh : sekali per komputer, pasang Blender (bpy) di out/bv
cd "$(dirname "$0")/../.."; mkdir -p out; [ -x out/bv/bin/python ] || python3 -m venv out/bv; out/bv/bin/python -c "import bpy" 2>/dev/null || out/bv/bin/pip install -q bpy numpy scipy shapely pillow; python3 -c "import cv2" 2>/dev/null || pip install -q opencv-python-headless pillow
out/bv/bin/python -c "import bpy;print('bpy',bpy.app.version_string)"
[ -f drone/mobil/rocky.blend ] || { mkdir -p drone/mobil; tar -xJf drone/mobil.tar.xz -C drone/mobil; }; ls drone/mobil
