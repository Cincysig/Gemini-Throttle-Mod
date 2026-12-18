# Render scripts

These scripts make the CAD-style pictures in `docs/images/` straight from the STL files in `print/`. Run them again after changing a part.

```
pip install trimesh numpy opencv-python cairocffi
gcc -O3 -shared -fPIC -o librast.so rast.c
python3 make_images.py                    # all images
python3 make_images.py hero steps         # only some
```

- `rast.c` is a small z-buffer rasterizer.
- `render.py` loads the parts and places them in the OpenHornet console frame. It also draws the WinWing Gemini, from the envelope boxes measured in the Fusion model.
- `make_images.py` sets the views and labels.
