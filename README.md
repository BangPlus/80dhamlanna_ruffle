# Lanna Dhamma Script Ruffle Archive

This is the working Ruffle version of the Lanna Dhamma Script learning archive. It is the recommended publication version for now because it preserves the original SWF lessons and plays them in modern browsers with Ruffle.

The pure HTML5 rebuild from extracted assets was attempted first, but it was not faithful enough. The extraction preserved many images, text files, buttons, frames, sprites, and ActionScript fragments, but the original Flash timeline, layers, transitions, and behavior relationships were not recoverable well enough for an accurate lesson experience.

Ruffle is used here because it runs the original SWF files directly. This keeps the layout, animation, buttons, sound, and ActionScript behavior much closer to the original website without requiring Adobe Flash Player.

## Paths

- Source SWF folder: `C:\dhammamahasati-migration\07_tools\LANNA\80dhamlanna\Webflash\อักษรธรรม`
- Output folder: `C:\dhammamahasati-migration\07_tools\LANNA\80dhamlanna_ruffle`

The original SWF files are not modified. The builder copies them into `assets/swf` with safe ASCII filenames.

## Build

```powershell
python .\80dhamlanna_ruffle\tools\build_ruffle_archive.py
```

## Inspect

```powershell
python .\80dhamlanna_ruffle\tools\inspect_swf_files.py
```

This writes:

- `swf_inventory.md`
- `swf_inventory.json`

## Preview

```powershell
python -m http.server 8080 -d .\80dhamlanna_ruffle
```

Open:

```text
http://localhost:8080
```

## Known Limitation

Ruffle is very good but may not support every Flash feature perfectly.

## Future Plan

Use this Ruffle version as the visual and behavioral reference while rebuilding selected lessons as true HTML5 later.
