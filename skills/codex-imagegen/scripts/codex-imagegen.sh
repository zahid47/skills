#!/usr/bin/env bash
set -eo pipefail

usage() {
  cat <<'EOF'
Usage:
  codex-imagegen.sh --prompt TEXT --out RELATIVE.png [--input FILE ...] [--force]
  codex-imagegen.sh --prompt-file FILE --out RELATIVE.png [--input FILE ...] [--force]

Runs Codex CLI's built-in $imagegen skill and verifies the requested output.
The output path must be relative to the current workspace.
EOF
}

fail() {
  printf 'codex-imagegen: %s\n' "$*" >&2
  exit 1
}

prompt=''
prompt_file=''
output=''
force=false
inputs=()

while (($#)); do
  case "$1" in
    --prompt)
      (($# >= 2)) || fail '--prompt requires a value'
      prompt=$2
      shift 2
      ;;
    --prompt-file)
      (($# >= 2)) || fail '--prompt-file requires a value'
      prompt_file=$2
      shift 2
      ;;
    --out)
      (($# >= 2)) || fail '--out requires a value'
      output=$2
      shift 2
      ;;
    --input)
      (($# >= 2)) || fail '--input requires a value'
      inputs+=("$2")
      shift 2
      ;;
    --force)
      force=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      fail "unknown argument: $1"
      ;;
  esac
done

[[ -z "$prompt" || -z "$prompt_file" ]] || fail 'use --prompt or --prompt-file, not both'
if [[ -n "$prompt_file" ]]; then
  [[ -f "$prompt_file" ]] || fail "prompt file not found: $prompt_file"
  prompt=$(<"$prompt_file")
fi
[[ -n "$prompt" ]] || fail 'a non-empty --prompt or --prompt-file is required'
[[ -n "$output" ]] || fail '--out is required'
[[ "$output" != /* ]] || fail '--out must be relative to the current workspace'
[[ "$output" == *.png ]] || fail '--out must end in .png'

IFS='/' read -r -a output_parts <<< "$output"
for part in "${output_parts[@]}"; do
  [[ "$part" != '..' ]] || fail '--out cannot contain .. path segments'
done

if [[ -e "$output" && "$force" != true ]]; then
  fail "output already exists; choose a new path or use --force with explicit replacement authorization: $output"
fi
[[ ! -L "$output" ]] || fail "output cannot be a symbolic link: $output"

for input in "${inputs[@]}"; do
  [[ -f "$input" ]] || fail "input image not found: $input"
done

command -v codex >/dev/null 2>&1 || fail 'Codex CLI not found; install it from https://developers.openai.com/codex/cli/'
codex login status >/dev/null 2>&1 || fail 'Codex CLI is not authenticated; run: codex login'

output_dir=${output%/*}
if [[ "$output_dir" != "$output" ]]; then
  mkdir -p "$output_dir"
else
  output_dir='.'
fi

workspace_root=$(pwd -P)
resolved_output_dir=$(cd "$output_dir" 2>/dev/null && pwd -P) || fail "cannot resolve output directory: $output_dir"
case "$resolved_output_dir/" in
  "$workspace_root/"*) ;;
  *) fail "resolved output directory escapes the current workspace: $output_dir" ;;
esac

input_note='No input images are attached. Generate a new image.'
if ((${#inputs[@]})); then
  input_note='Input images are attached in CLI order. Treat them as edit targets or references exactly as described in the user request.'
fi

overwrite_note='Do not overwrite any existing file.'
if [[ "$force" == true ]]; then
  overwrite_note='The user explicitly authorized replacing only the requested output path.'
fi

printf -v task '%s\n\n%s\n%s\n\nUser request:\n%s\n\nRequired output:\n- Use the built-in image generation tool, not scripts/image_gen.py or the Images API.\n- Save the final selected image at this exact workspace-relative path: %s\n- Create a genuine PNG file at that path.\n- Do not create or modify any other workspace file.\n- %s\n- Do not finish until that file exists and is non-empty.\n- In the final reply, report the exact saved path and the final image prompt.' \
  'Use $imagegen to generate or edit exactly one raster image.' \
  "$input_note" \
  'Follow the built-in imagegen skill for prompt shaping, editing invariants, inspection, and non-destructive behavior.' \
  "$prompt" \
  "$output" \
  "$overwrite_note"

cmd=(
  codex exec
  --ephemeral
  --skip-git-repo-check
  --enable image_generation
  --sandbox workspace-write
  --cd "$PWD"
)
for input in "${inputs[@]}"; do
  cmd+=(--image "$input")
done

"${cmd[@]}" "$task"

[[ -s "$output" ]] || fail "Codex finished without creating a non-empty output: $output"
[[ ! -L "$output" ]] || fail "Codex created a symbolic link instead of an image: $output"
png_signature=$(LC_ALL=C od -An -tx1 -N8 "$output" | tr -d ' \n')
[[ "$png_signature" == '89504e470d0a1a0a' ]] || fail "output is not a valid PNG file: $output"
printf 'codex-imagegen: saved %s\n' "$PWD/$output"
