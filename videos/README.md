# Website video library

Keep recordings and edited videos here, in separate folders for each app:

- `pp-pdf-reader/<video-name>/`
- `pp-notebook/<video-name>/`

Within each video folder:

- `originals/`: unmodified user recordings (when supplied).
- `edited/`: final video, poster, and captions.
- `previous/`: superseded versions, when applicable.
- Editing scripts and edit notes live beside these folders.

Workflow: the user records; edit the recording, add concise legends and illustrative touch cues, review the result, then update the matching website card. Preserve the source recording. Never modify app source code.

This library sits outside MkDocs `docs/`, so source recordings and previous versions are not published. Copy only the approved video, poster, and captions to the app website's served assets. PDF Reader serves these from `website/docs/pdf-reader/assets/videos/`; Notebook serves them from `website/docs/assets/notebook/`.

The existing Notebook clips were archived from their current website assets; their original recordings were not available.
