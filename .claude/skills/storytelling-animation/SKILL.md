---
name: storytelling-animation
description: Turn a short-form topic into a retention-focused spoken script and timed visual storyboard for motion graphics. Use when asked to write or animate reels, shorts, TikToks, explainer clips, or punchy social storytelling videos.
---

# Storytelling Animation

Create a short-form video plan that a designer or animator can execute.

## Workflow

1. Gather only the inputs that change the creative plan:
   - Topic or source material
   - Audience
   - Target duration
   - Preferred format: 9:16, 1:1, or 16:9
   - Tone and intended emotion
   - Required facts or calls to action

   If the user supplies none, ask for the topic and target duration. Use sensible
   defaults only for clearly secondary choices.

2. Build the story around one central question:
   - State the audience's common belief.
   - Name the pain or desired outcome.
   - Introduce a credible contrasting truth or surprising reveal.
   - Answer the opening question, then open the next question.
   - Finish with one clear takeaway or action.

3. Deliver these artifacts:
   - `brief.md`: audience, value promise, question chain, emotion, and constraints
   - `script.md`: timed, spoken copy with no filler
   - `storyboard.json`: machine-readable scenes and visual direction
   - `storyboard.md`: a human-readable scene table

4. Keep the script simple and direct:
   - Prefer active voice and short sentences.
   - Use sixth-grade-level language unless technical terms are essential.
   - Define technical terms with one plain sentence.
   - Repeat the central idea once in a more concrete form.
   - Remove setup that is not needed to create the next question or deliver value.

5. Make every scene do a job:
   - Hook or value: `hook`
   - Common belief or tension: `context`
   - Contrasting reveal: `reveal`
   - Proof or explanation: `proof`
   - Emotional turn or consequence: `emotion`
   - Takeaway or action: `payoff`

## Scriptwriting Guardrails

- Signal the value within the first five seconds.
- Use contrast: expectations versus reality, or A versus B.
- Do not present an unsupported claim as fact.
- Keep one major idea per beat.
- Favor one visual change or clear emphasis at each spoken transition.
- Build anticipation before a meaningful reveal, but avoid misleading edits.
- Use rhythm: mix short, medium, and occasional longer sentences.
- Match the motion to the emotion: calm, tense, playful, urgent, or triumphant.
- Remove tangents, repeated setup, and decorative wording.

## Storyboard Schema

Write `storyboard.json` with this shape:

```json
{
  "title": "Video title",
  "format": "9:16",
  "fps": 30,
  "canvas": {"width": 1080, "height": 1920},
  "scenes": [
    {
      "id": "hook-1",
      "type": "hook",
      "start": 0,
      "duration": 3,
      "narration": "Your line here.",
      "visual": "What the viewer sees.",
      "motion": "How the visual moves.",
      "caption": "On-screen text.",
      "audio": "Music and sound effect direction.",
      "emotion": "shock"
    }
  ]
}
```

Rules:

- Scene IDs are lowercase and unique.
- `start`, `duration`, and `fps` are numbers.
- Duration must be greater than zero.
- Scenes must not overlap.
- Scene IDs and all scene fields in the schema are required.
- Keep narration close to the target duration: roughly 150 spoken words per minute.
- A scene can hold 1 to 3 short visual ideas; larger ideas become more scenes.

Validate the storyboard before delivering it:

```bash
python3 .claude/skills/storytelling-animation/scripts/validate_storyboard.py storyboard.json
```

## Animation Output

Unless the user requests another tool, describe scenes as timeline-ready motion:

- Set a composition name and dimensions.
- Give each scene a clear in/out motion.
- Specify easing in plain terms, such as `fast in, soft settle`.
- Use 3 to 8 words for primary on-screen text.
- Keep captions to two lines on mobile.
- Put emphasis on one word or image per beat.
- Do not put a long paragraph on screen.
- State transitions as cuts, pushes, reveals, wipes, or dissolves.

For code-based animation, prefer the user's existing stack. When no stack is
specified, produce a framework-neutral storyboard first and wait to implement
code unless implementation was requested.

Read `references/storytelling-principles.md` for the implementation checklist.
