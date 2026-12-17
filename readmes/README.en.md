# qu-ai-wei

[简体中文](../README.md) | English | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

> ⚠️ **0.x development release:** Rules, categories, and interfaces may still change. Feedback is welcome through [issues](https://github.com/LifelongLazyLearner/qu-ai-wei/issues), [discussions](https://github.com/LifelongLazyLearner/qu-ai-wei/discussions), or pull requests.

qu-ai-wei rewrites **Simplified Chinese** that shows common AI-writing symptoms while preserving facts, meaning, evidence strength, formality, and the source voice. It can reorganize sentences, paragraphs, and long-form structure; the symptoms are editing signals, not proof of authorship.

This README is available in several languages, but the skill itself edits prose whose primary language is Simplified Chinese. Necessary product names, technical terms, abbreviations, and other embedded terms are preserved.

The edit depends on what the reader needs. In instructions, readers should see who each step applies to before they act. In an explanation, claims stay close to the evidence. In a personal story, the editor follows the author’s phrasing and timing. You get one draft.

## See It Work

[Compare three Simplified Chinese drafts and their rewrites](../README.md#看效果). Pick a version before revealing which one used qu-ai-wei. See the [editing examples](../references/examples.md) for details.

## Install

With Node.js 22.20.0 or later, npm and Git installed, run this command in your project directory.

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei
```

The CLI version is 1.10.1. It installs the skill from GitHub’s `main` branch. To upgrade or repair a partial install, rerun the command in the original project with the same tools. Add `-g` for a global install. Back up local edits first.

For a specific [release](https://github.com/LifelongLazyLearner/qu-ai-wei/releases), append `/tree/v0.11.0` to the URL, replacing the example tag as needed. A pinned tag stays pinned on update. The skills.sh preview may lag. Check that the installed directory includes `SKILL.md`, `VERSION`, all six files in `references/` and `agents/openai.yaml`. If the Codex installer omitted subdirectories, use the full release ZIP.

## Use

Before pasting or uploading a draft, remove private details locally and replace passwords, API keys and session tokens with `[REDACTED]`. In automated workflows, do this before calling the model. A refusal comes after the model receives the input. Revoke or rotate any credential sent by mistake.

After installation, start a new session or reload skills as required by your tool, then ask:

```text
Use qu-ai-wei to edit the following Simplified Chinese text naturally. Preserve the meaning and voice. Return only the final text.

[paste the Simplified Chinese draft with private details and credentials removed]
```

This request returns just the text when safe. Omit “Return only the final text” for normal mode. In normal mode, qu-ai-wei checks editing authority and protected content, then returns a final version with a short polishing report. An explicit request to rewrite, edit, polish, humanize, or use this skill authorizes editing even when the text is human-written. It leaves the text alone when the request does not authorize editing. An authorized edit can still keep wording that already reads naturally.

## Final Text Only

When qu-ai-wei is one step inside a larger workflow, request embedded mode:

```text
Use qu-ai-wei to revise the following PR description. Return only the final text:

[paste the Simplified Chinese draft with private details and credentials removed]
```

Embedded mode runs the same checks. When a safe revision is possible, it exposes only the final text; when authority or necessary context is missing, it returns the source unchanged, asks a question, or reports the block. It does not grant permission to write files, commit, publish, or send anything.

## Boundaries

qu-ai-wei does not translate or write from scratch, invent missing opinions or details, rewrite a person's established voice, or help bypass AI-use policies.

See [SKILL.md](../SKILL.md) for the complete execution rules. The method was inspired by [humanizer](https://github.com/blader/humanizer), with Chinese translationese guidance informed by [yage.ai](https://yage.ai/share/ai-chinese-translationese-20260418.html). Licensed under the [MIT License](../LICENSE).
