# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
The HR prompt in Test A worked for structure, because it gave three fixed fields, but it produced a short summary instead of a job posting. The journalist prompt in Test B conflicted with the task in a different way: it had no format rules, so the AI wrote a long, generic posting with no trace of Mira's voice and added details that were not in the brief. Test C kept the exact structure of Test A (four fields, two sentences, short bullets) and added only a little of Mira's voice in the title, so it was the most usable result but less witty than I expected.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the structure instructions (fixed fields and sentence limits) over the witty style, because they were specific and easy to follow exactly, while the style was a general description.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1 the two instructions conflicted, so the AI squeezed everything into a few lines and the result was broken: it started with a plain line about the team instead of a compelling opening, and its last sentence was cut and mixed up. In Step 2, once I wrote that the 5-line maximum comes first, the answer was clean, exactly 5 lines, with a strong first line, so an explicit hierarchy gives the AI a rule to follow instead of guessing.

**Which instruction takes priority in a job posting, and why (1 sentence):**
The structure and length limit should take priority over style, because a posting that breaks its format is hard to scan and hard for an ATS to read, and the style can still be added inside those limits.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose Mira's persona description because it states her voice (witty, honest, curious) and her habit of asking what something really feels like, which gives the AI a concrete voice to copy.

**How the style reference changed the output (2 sentences):**
The posting keeps the four fixed fields, but it opens with a curious question and an energetic title instead of a plain description of the role. The structure did not change, so the style reference adds voice inside the fields without breaking them.

<<<<<<< HEAD

=======
>>>>>>> 667227b (add)
---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
I was surprised that the AI did not follow my instruction about the field names consistently: with the same instruction, it kept them in English in one French posting and translated them in the other two, and it added blank lines between fields in those two. The language change made it treat the format as less strict, so I had to write the exact French field names in the prompt instead of only saying what to keep.

**3 tips for consistent content across different inputs:**
1. Fix the structure with named fields, an exact order and length limits, so every brief gets the same layout.
2. Say clearly what is forbidden (inventing facts, Markdown) and what to do when information is missing.
<<<<<<< HEAD
3. For a language version, write the exact field names and words to keep, instead of describing them, because the AI is not consistent when you leave it open.
=======
3. For a language version, write the exact field names and words to keep, instead of describing them, because the AI is not consistent when you leave it open.
>>>>>>> 667227b (add)
