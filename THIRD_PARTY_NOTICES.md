# Third-party notices

This repository is an orchestration layer. It references, but does **not**
bundle, the following third-party tools. Each remains under its own license.

## wewrite

- Repository: https://github.com/imraywang/wewrite
- License: MIT
- Copyright (c) 2026 OpenClaw
- Role: content pipeline (topic → writing → review → scoring) and CLI.

The full MIT license text is available at the upstream repository's `LICENSE`
file. No code from wewrite is copied into this repository.

## gzh-design-skill

- Repository: https://github.com/isjiamu/gzh-design-skill
- License: GNU Affero General Public License v3.0 (AGPL-3.0)
- Copyright (C) 2026 甲木 (Jiamu) × 摸鱼小李 (Moyu Xiaoli)
- Role: layout decoration (image containers, backgrounds, emoji) and
  WeChat-HTML validation.

The full AGPL-3.0 license text is available at the upstream repository's
`LICENSE` file. No code from gzh-design-skill is copied into this repository.

## Licensing implication

Because gzh-design-skill is AGPL-3.0:

- Referencing it from documentation and invoking it at runtime is an
  "aggregate" use — this repository stays under its own MIT license.
- Copying, merging, or distributing its code inside this repository would make
  the combined work a derivative work subject to AGPL-3.0, with corresponding
  source-disclosure obligations. Avoid bundling it if you want to keep this
  repository MIT-licensed.
