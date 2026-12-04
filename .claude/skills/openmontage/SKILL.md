---
name: openmontage
description: Use the native OpenMontage engine in Claude Code to inspect a production, render an existing composition, or review a cut with local tools.
argument-hint: '[project-id] [task]'
---

Read `AGENT_GUIDE.md` and interpret `$ARGUMENTS` as the project and the requested task. Check the local server with `mcp__openmontage__openmontage_doctor`. If the tools are unavailable, follow `docs/claude-code-local.md` to connect the server from the OpenMontage root.

For an existing project, call `mcp__openmontage__openmontage_project`. Read the pipeline manifest and the director skill for the requested stage. Read its existing assets and edit decisions. Continue the recorded workflow, including native checkpoints and review gates.

- For an already authored cut, use `mcp__openmontage__openmontage_render_project` with a new output filename and the relevant mix. Use a smaller scale for a Remotion atelier preview when requested. For new or custom render operations, use `mcp__openmontage__video_compose` and honor the project's chosen runtime.
- For a visual re-edit, match each shot to the narration beat and identify the specific action, graphic, reveal, or transition it needs. Review a short section for pacing and legibility before applying the treatment to the full piece.
- In renemonster01, use `mcp__openmontage__image_cutout` when independent subject motion would serve a beat. Inspect the transparent PNG, then animate it with the composition's existing engine. Use `mcp__openmontage__shot_similarity` on images or selected frames to identify pairs worth reviewing. Keep any removal or replacement as an editorial decision.
- After a render, use `mcp__openmontage__visual_qa` to check duration, dimensions, audio and sample frames. Inspect the returned thumbnails at the requested moments and distinguish what can be verified from frames and what requires playback.
- Use `/backlot` to open the production board for the project.

For a new production, choose the pipeline and follow the preflight and stage instructions. The MCP connection covers local editing, rendering and QA. Use the normal OpenMontage workflow for any separate provider the user has approved.
