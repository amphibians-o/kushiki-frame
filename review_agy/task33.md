# Consultation: split the work into phases — (A) put the paper on Git, (B) make a sleep-inducing explanatory ASMR reading video

Read `paper.md` (v8.3, ~90k chars; skim abstract, §1, §5.8–5.12, §9–§10) and `guide-ja.md`, `tests-ja.md` in this dir. No shell.
Facts: dir is NOT a git repo yet; git 2.56 and `gh` are installed, logged in as account `amphibians-o` (scopes repo, workflow); global git user.name/email are unset.
The paper: unpublished working paper, statuses: frame (§3–§4), equiangular closed forms (5.2–5.4, 5.10), Gaussian-readout idealisation (5.8, 5.9, 5.11, 5.12, Cor 5.6), one conjecture (a) open, (b)(c) withdrawn; 122 numeric checks; 15 Lean theorems; the "Kūshiki / form-emptiness" reading is only a label; geometry claims are model-scoped (v8.3).
Goal B: a Japanese "寝落ち用" (sleep/fall-asleep) explanatory ASMR reading video built from a plain-language explanation of THIS paper — calm, slow, no sudden loudness; should not overclaim; the viewer should learn the real claims and their statuses.

Deliver:
1. Phase split for (A) git: repo init → what to commit (include review_agy/, jev/, lean/ build artefacts? .gitignore?) → private first vs public → licence / README → tag/version (v8.3) → push (needs human OK) → what must NOT be published yet (priority/first-publication: is this paper disclosable before a preprint? your call as a reviewer).
2. Phase split for (B) ASMR video: from paper → plain script (length, structure in blocks, what to say about withdrawn (b)(c), how to phrase "モデル内の定理" without breaking the calm) → TTS voice choice (prefer an in-house/local TTS pipeline over paid cloud; state what to decide) → audio assembly (segment lengths, ambience, no sudden transients) → minimal visuals (title card / waveform / none) → claim-status check gate (script must match the paper's statuses) → upload gate (human only).
3. Order & dependencies: which bytes first, what can run in parallel, what the human must decide before each gate.
4. Risks: 5 items max (e.g. disclosure of an unpublished paper, overclaim in the script, TTS misreads of symbols, 30-min script burn-out, copyright of the 空色 framing).
5. "Next action now" list (max 5 bullets), each <= 20 words.

## Output (Japanese; <= 900 chars; use short headings A/B/order/risks/next)