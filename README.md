# VirtualPrasad-3D-Video-Creator

A starter, free-to-run procedural 3D motion video creator using Blender and FFmpeg on GitHub Actions.

## First test
1. Open the **Actions** tab.
2. Select **Render Free 3D Motion Video**.
3. Press **Run workflow**.
4. Enter a short title, choose vertical or horizontal, and keep duration at 8 seconds for the first test.
5. When the workflow finishes, open its run and download the `virtual-prasad-3d-video` artifact.

## What this starter does
- Creates an original procedural 3D scene (animated orbit ring, glowing core, extruded 3D title, animated camera).
- Renders frames with Blender.
- Encodes the frames as MP4 with FFmpeg.
- Uploads the MP4 as a temporary GitHub Actions artifact.

## Important limitations
- This is a first technical prototype, not yet a complete script-to-video AI system.
- The initial version uses a procedural visual scene; it does not yet add narration, subtitles, stock footage, or music.
- GitHub-hosted runners have time, storage, and usage limits. A public repository does not make every external service or all compute unlimited.
- Never put passwords, API keys, private voice recordings, or personal data in this public repository.
- The project does not publish or schedule to social platforms. Human approval remains required.

## Copyright and assets
The 3D objects and scene are generated from original code. Add only audio, fonts, images, and other assets whose licenses explicitly permit the intended use, and retain license records.
