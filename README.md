# ZERO-TO-MASTER

Universal adaptive learning and teaching engine. It is designed for **any suitable topic or skill**, not a single subject.

## One source of truth

- Canonical instructions: [`ZERO-TO-MASTER.md`](./ZERO-TO-MASTER.md)
- OpenClaw Skill package: [`integrations/openclaw/zero-to-master/`](./integrations/openclaw/zero-to-master/)
- ChatGPT Custom GPT adapter: [`integrations/chatgpt/GPT-INSTRUCTIONS.md`](./integrations/chatgpt/GPT-INSTRUCTIONS.md)
- Build/sync script: [`scripts/build-integrations.py`](./scripts/build-integrations.py)

Edit the root `ZERO-TO-MASTER.md` only. Then run the build script to refresh the distributed copies. Do not hand-edit generated copies.

## Activation commands

Use the same phrases on both platforms:

- `Call ZERO-TO-MASTER`
- `Call, teach me: [topic]`
- `Teach me: [topic]`
- `Continue learning`
- `Test me`
- `Explain again: [concept]`
- `Learning checkpoint`

OpenClaw also exposes the slash command `/zero-to-master`.

## Install in OpenClaw

The packaged Skill is at `integrations/openclaw/zero-to-master/`.

Copy the complete `zero-to-master` folder into your OpenClaw workspace's `skills/` directory, so the final structure is:

```text
<OpenClaw workspace>/
└── skills/
    └── zero-to-master/
        ├── SKILL.md
        └── references/
            └── ZERO-TO-MASTER.md
```

Then verify discovery with `openclaw skills list`. Start a new session or restart the gateway if the current session does not see the updated Skill. OpenClaw's current skill format and loading workflow are documented at https://docs.openclaw.ai/tools/creating-skills.

## Install in ChatGPT

1. Create a Custom GPT in the GPT editor.
2. Copy the contents of [`integrations/chatgpt/GPT-INSTRUCTIONS.md`](./integrations/chatgpt/GPT-INSTRUCTIONS.md) into its Instructions field.
3. Upload [`integrations/chatgpt/knowledge/ZERO-TO-MASTER.md`](./integrations/chatgpt/knowledge/ZERO-TO-MASTER.md) to its Knowledge.
4. Add the suggested conversation starters from the instruction file.
5. Save the GPT.

The adapter and Knowledge file are separate because the Custom GPT's Instructions field controls activation while the Knowledge file contains the full canonical teaching method.

## Synchronize after editing the core

From the repository root, run:

```powershell
python .\scripts\build-integrations.py
```

The script copies the canonical core into both platform packages. It requires only Python's standard library.

## Progress between platforms

OpenClaw and ChatGPT do not automatically share a live lesson state just because they use the same instructions. Use `Learning checkpoint` in one platform and paste the result into the other to continue accurately.

## Repository layout

```text
ZERO-TO-MASTER/
├── ZERO-TO-MASTER.md
├── integrations/
│   ├── openclaw/
│   │   └── zero-to-master/
│   │       ├── SKILL.md
│   │       └── references/
│   │           └── ZERO-TO-MASTER.md
│   └── chatgpt/
│       ├── GPT-INSTRUCTIONS.md
│       └── knowledge/
│           └── ZERO-TO-MASTER.md
└── scripts/
    └── build-integrations.py
```
