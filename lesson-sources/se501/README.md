# SE501 · Whole Life

[Six architecture diagrams](../../software-engineering-501/architecture.md) · [Purchase worksheet](../../software-engineering-501/equipment.md)

One physical Studio hosts isolated engineering, staging and runtime services. A Mini is optional if testing demonstrates a need for independent availability.

Edit figures.py for diagram content, equipment.py for prices and quantities, and architecture.md for explanations. Run python3 lesson-sources/se501/publish_page.py with Python-Markdown, then python3 sitegen/check_site.py . from the repository root. Review SVGs at phone and desktop widths. The written labs and diagrams can be published separately from future recordings.

## V2 reference

Edit reference.md, identity.md, phone.md and migration.md in software-engineering-501 directly. Keep project.json synchronized with the teaching contract. The v2 reference table supersedes the single-host hardware exercise for this variant only. Recalculate quantities times price after edits. The four chapters use simulated examples and share the existing renderer. Keep private inventories and operational details out of this repository.

The network worksheet and CSV come from network.py. Edit its prices there. Use simulated exercises only. The ten films use the scenes in films/lessons.json. With Pillow, Avenir Next and ffmpeg on macOS, run `python3 lesson-sources/se501/films/render.py /path/to/clips` from the repo root with six numbered narration clips per lesson (01-1.mp3 through 10-6.mp3). Then run publish_page.py as above. Check caption timing, media playback and the course index before publishing.

The directory is rendered from landing.py and the video timings. Edit handbook.md for full lab instructions and acceptance criteria. Run sitegen/stamp_versions.py after publishing, followed by scripts/build_ai_index.py --search-only and sitegen/check_site.py to validate the public build.
