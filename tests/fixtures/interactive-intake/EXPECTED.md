# Expected answered-turn checks (manual acceptance checklist)

After `ANSWERS.txt`, a valid route package must contain. These checks are manual unless an automated structural test says otherwise:

- the four intake values copied into `INTAKE LOCKS`;
- one independent Nano Banana 3 Visual Style Prompt unless explicitly opted out;
- the route-specific image/reference prompts required by the selected route. Start + End Frames requires independent `START-FRAME` and `END-FRAME` prompts plus a separate connecting video prompt;
- for Start + End Frames, an explicit statement that endpoint images do not prove intermediate motion;
- for Text-to-Prompt, a separate video prompt with no invented image inputs;
- for Manga-to-Prompt, page/panel prompts mapped to Shot and Beat IDs;
- for Reference Photos, a reference manifest that marks missing attachments and unverified identity checks;
- shots and beats with complete 0–12s coverage;
- a preflight result and unresolved model/account uncertainty;
- no image or video generation request.
