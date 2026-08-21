---
name: codex-imagegen
description: Use Codex CLI's built-in $imagegen skill to generate or edit PNG files
---

# Generate images through Codex CLI

Pass image jobs to Codex CLI's built-in `$imagegen` skill. Do not copy its prompting rules or call the OpenAI Images API.

## Before running

- Confirm `codex` is installed and `codex login status` succeeds.
- Work from the directory that should receive the image.
- Choose a `.png` output path inside that directory.

Built-in generation uses the user's Codex sign-in and general Codex usage limits. It does not need `OPENAI_API_KEY`. If Codex is missing or logged out, stop and give the user the needed install or login command. Never ask them to paste credentials into chat.

## Generate an image

Find the directory containing this `SKILL.md`, then run:

```bash
bash <skill-directory>/scripts/codex-imagegen.sh \
  --prompt "A minimal editorial illustration of a red fox reading" \
  --out "assets/fox-reading.png"
```

## Edit or reference an image

Add each local image with `--input`. In the prompt, identify images by their CLI order and say what each one is for.

```bash
bash <skill-directory>/scripts/codex-imagegen.sh \
  --prompt "Edit target: Image 1. Replace only the sky with an overcast sky. Keep the building, crop, and colors unchanged." \
  --input "references/building.png" \
  --out "assets/building-overcast.png"
```

Repeat `--input` for more images. For a long prompt, use `--prompt-file <path>`. Add `--force` only when the user explicitly approved replacing the output file.

The script calls `codex exec` with `$imagegen`, enables `image_generation`, and passes each input through `-i`. It uses the workspace-write sandbox. It blocks output paths outside the current directory, prevents accidental replacement, and checks the final PNG signature.

Never add `--dangerously-bypass-approvals-and-sandbox`. If the image belongs elsewhere, change into that workspace before running the script.

## Check the output

Open the image when an image viewer is available. Report the saved path, whether Codex generated or edited it, the prompt, and any visible flaw. A successful Codex message is not enough. The helper must exit successfully.

## Official docs

- [Codex image generation](https://learn.chatgpt.com/docs/image-generation)
- [Codex CLI commands and `codex exec`](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
