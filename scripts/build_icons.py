#!/usr/bin/env python3
"""Renders the app's icons from their SVG sources in app/icons/ into app/public/ (make icons).

    favicon.svg          -> favicon.svg (copied), favicon-32.png, favicon.ico (16, 32, 48 pixels)
    icon.svg             -> icon-192.png, icon-512.png (purpose "any": the tile with its shadow)
    maskable.svg         -> icon-maskable-512.png, apple-touch-icon.png (180; full bleed, because
                            both get cut to the platform's own shape)

The PNGs are committed (Git LFS), so building the app does not need this script; run it after
changing an SVG. Rendering uses libvips (`vips`, package libvips-tools), which draws SVG with
librsvg. favicon.ico holds the PNG renderings as they are (the ICO format allows PNG entries).
"""
import pathlib, shutil, struct, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE, TARGET = ROOT/'app/icons', ROOT/'app/public'
PNGS = [('favicon.svg', 'favicon-32.png', 32), ('icon.svg', 'icon-192.png', 192), ('icon.svg', 'icon-512.png', 512),
        ('maskable.svg', 'icon-maskable-512.png', 512), ('maskable.svg', 'apple-touch-icon.png', 180)]
ICO_SIZES = [16, 32, 48]


def render(svg, png, size):
    """Renders a square SVG to a PNG of size x size pixels, keeping the alpha channel."""
    width = float(subprocess.run(['vipsheader', '-f', 'width', str(svg)], check=True, capture_output=True, text=True).stdout)
    subprocess.run(['vips', 'copy', f'{svg}[scale={size / width}]', str(png)], check=True)


def ico(images):
    """An ICO file of PNG images given as (size, bytes)."""
    head = struct.pack('<HHH', 0, 1, len(images))
    offset, entries, data = 6 + 16 * len(images), b'', b''
    for size, png in images:
        entries += struct.pack('<BBBBHHII', size % 256, size % 256, 0, 0, 1, 32, len(png), offset + len(data))
        data += png
    return head + entries + data


def main():
    if not shutil.which('vips'): sys.exit('vips not found: install libvips-tools')
    TARGET.mkdir(parents=True, exist_ok=True)
    shutil.copy(SOURCE/'favicon.svg', TARGET/'favicon.svg')
    for svg, png, size in PNGS:
        render(SOURCE/svg, TARGET/png, size)
    with tempfile.TemporaryDirectory() as tmp:
        images = []
        for size in ICO_SIZES:
            png = pathlib.Path(tmp)/f'{size}.png'
            render(SOURCE/'favicon.svg', png, size)
            images.append((size, png.read_bytes()))
    (TARGET/'favicon.ico').write_bytes(ico(images))
    print('icons ->', TARGET.relative_to(ROOT), ', '.join(['favicon.svg', 'favicon.ico'] + [p for _, p, _ in PNGS]))


if __name__ == '__main__':
    main()
