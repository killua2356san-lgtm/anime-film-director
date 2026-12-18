# Daily delivery and requested exports

Show the complete prompts in the conversation after intake. An export accompanies this response when requested; it never replaces it. Do not submit image or video generation merely because a prompt or archive is requested.

## Export a scene package

Keep the independent Visual Style Prompt, route images and video prompt in separate UTF-8 files. A useful layout is:

```text
scene-name/
  README.md
  INTAKE.md
  SCENE.md
  BEATS.md
  SHOTS.md
  CONTINUITY.md
  NANO-BANANA-3-STYLE.txt
  images/
  VIDEO-PROMPT.txt
  REVIEW.md
```

Include `images/PAGE-01.txt` for each manga page, `images/START-FRAME.txt` and `images/END-FRAME.txt` for the endpoint route, or `REFERENCES.md` for reference photos. Omit inapplicable files. Repeat page/shot/beat IDs in the manifest. One manga page has one video prompt by default; use `VIDEO-PAGE-01.txt` for multi-page exports. Put the selected model, duration, aspect ratio, route, version and input roles in README. A style prompt remains separate even when a route uses other still prompts.

If the user opts out of the independent style prompt, record that decision and omit its file. Do not invent image files, generated takes, validation results or source-photo attachments. A reference manifest may describe planned roles but must distinguish supplied images from placeholders.

## Validate and deliver

From the installed skill directory, run the following with the exported prompt's actual path and planned duration:

```bash
python3 scripts/validate_prompt.py path/to/VIDEO-PROMPT.txt --seconds 10
python3 scripts/check_semantic.py path/to/VIDEO-PROMPT.txt
```

Then review geography, contact, camera, sound and the final state manually. The semantic script is a lexical aid. Passing either script does not establish generated motion or audio quality. Record the actual command and result in REVIEW.md.

ZIP the scene directory when requested, retaining the folder structure. A requested DOCX or PDF should contain the same complete prompt text, intake locks and review limits. Document creation uses whatever document tools are available; this skill does not include a DOCX renderer. Keep editable TXT/Markdown exports alongside a document when requested. Check text extraction and pagination after conversion.

For subsequent revisions, change the requested scene files, record the reason, rerun relevant checks and display the revised complete prompt inline. Preserve prior versions when a comparison is requested.
