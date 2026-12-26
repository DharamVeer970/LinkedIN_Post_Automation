"""
post_prompts.py - single source of truth for ALL text prompts, topic sources,
and image-style presets used by linkedin_pipeline.py.

Edit THIS file to change how posts sound, what topics are covered, and what
the generated artwork looks like - no need to touch the pipeline code.
"""

# ====================================================================
# 1) TOPIC DOMAINS - live, source-driven topic areas.
#    Keep these as domains and RSS sources only: do not add fixed post ideas here.
#    The pipeline accepts only recent, dated headlines from these feeds.
# ====================================================================
TOPIC_DOMAINS = {
    "AI & Technology": {
        "feeds": [
            "https://export.arxiv.org/rss/cs.AI",
            "https://export.arxiv.org/rss/cs.CL",
            "https://www.artificialintelligence-news.com/feed/",
            "https://blog.google/technology/ai/rss/",
            "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
        ],
    },
    "Software & Automation": {
        "feeds": [
            "https://hnrss.org/frontpage",
            "https://github.blog/feed/",
            "https://www.smashingmagazine.com/feed/",
        ],
    },
    "AI Models & Developer News": {
        "feeds": [
            "https://export.arxiv.org/rss/cs.AI",
            "https://export.arxiv.org/rss/cs.CL",
            "https://export.arxiv.org/rss/cs.SE",
            "https://hnrss.org/frontpage",
            "https://techcrunch.com/category/artificial-intelligence/feed/",
        ],
    },
    "Productivity & Career": {
        "feeds": [
            "https://hnrss.org/frontpage",
        ],
    },
    "Science & Future": {
        "feeds": [
            "https://www.sciencedaily.com/rss/all.xml",
        ],
    },
}

# Headlines older than this are never eligible for a post.  Tune this value if
# you publish less often and want a wider selection of still-current stories.
TOPIC_MAX_AGE_DAYS = 5
TOPICS_PER_FEED = 10

# dict.fromkeys preserves source order while avoiding duplicate feeds shared by domains.
ALL_RSS_FEEDS = list(dict.fromkeys(
    feed for domain in TOPIC_DOMAINS.values() for feed in domain["feeds"]
))


CONCEPT_VISUAL_EXAMPLES = """
- Parallel/divided work (e.g. multiple specialized agents each owning a task):
  several distinct real workers or objects positioned side by side in one
  frame, each doing a visibly different action, unified by shared lighting -
  NOT a single path or sequence.
- Sequential/step-by-step (e.g. a journey, a growing process over time):
  one continuous path or progression the eye follows in order, like a trail
  with waypoints, or the same subject shown across successive stages.
- Comparison/contrast (e.g. X vs Y, old way vs new way):
  a clean visual split between two real scenes or objects that embody each
  side, unified by matching composition and lighting.
- Hierarchy/framework (e.g. levels of a skill, a pyramid of needs):
  physical objects stacked or layered by size/height, biggest or foundational
  at the base.
- Overlap/intersection (e.g. where two ideas or skill sets meet):
  two or three translucent forms (light, glass, fabric) physically overlapping,
  the overlap itself visually distinct.
- Single powerful insight/quote: one quiet, evocative real moment or object
  that embodies the idea - no need for multiple elements at all.
"""


VISUAL_DIRECTIONS = [
    "6-panel comic strip with expressive characters and thick black panel borders",
    "4-panel mistake-to-fix story with warning icons, anxious face, then resolution",
    "two-character dialogue scene with short speech bubbles and a clear visual punchline",
    "hand-drawn bridge metaphor connecting old workflow to better outcome",
    "before-and-after split sketch showing broken process versus safer process",
    "whiteboard doodle map with arrows, simple objects, and one central metaphor",
    "ladder of levels where each step shows a practical maturity stage",
    "cause-effect chain with objects triggering the next visible consequence",
    "warning-to-solution scene with hazard signs, guardrails, and a final safe path",
    "mini roadmap with 3 checkpoints drawn as physical gates or stations",
    "workbench scene where people compare modular pieces and choose the safer one",
    "factory line metaphor where bad inputs are inspected before deployment",
    "detective investigation board with clues, pins, and a clear root-cause reveal",
    "mentor-student whiteboard lesson with one confused learner and one clear fix",
    "control-room scene with dashboards replaced by physical gauges and human review",
]


# ====================================================================
# 3) TEXT PROMPTS - each function returns the full prompt string.
# ====================================================================

def content_prompt(topic: str) -> str:
    return (
        f"Write a scroll-stopping LinkedIn post about: '{topic}'.\n"
        "Style rules:\n"
        "- Open with a punchy one-line hook (bold claim, surprising fact, or provocative question) "
        "ending with a fitting emoji.\n"
        "- Follow it with 3-4 short, punchy paragraphs (1-2 sentences each). No fluff.\n"
        "- Use 5-7 relevant emojis total. Place them where they add emphasis; never use two in a row, "
        "and do not force one into every paragraph.\n"
        "- Weave 2-3 relevant hashtags naturally INSIDE the body sentences "
        "(e.g. '...thanks to #AgenticAI ...'), not all dumped at the end.\n"
        "- Include one clear, concrete takeaway or actionable insight.\n"
        "- Make the final non-hashtag line a concise question or call-to-action that invites comments.\n"
        "- End with a final line of 3-5 additional hashtags "
        "(e.g. #AI #Innovation #Growth). This final hashtag line is mandatory.\n"
        "- Before answering, silently self-check every rule above (hook under 200 characters, "
        "5-7 relevant emojis, hashtags woven into the body, a final question or CTA followed by the "
        "mandatory final hashtag line, one clear concrete takeaway, and NO cliches like 'game-changer', "
        "'in today's world' or "
        "'delve into') and fix anything that fails. Getting it right first time avoids a "
        "whole extra review round.\n"
        "Return only the post text, nothing else."
    )


def critique_prompt(post_text: str) -> str:
    return (
        "You are a strict, experienced LinkedIn content critic for a broad professional audience. "
        "Evaluate this draft on:\n"
        "1. HOOK: is the first line under ~200 characters and strong enough to stop the scroll?\n"
        "2. CLICHES: does it use tired phrases like 'game-changer', 'in today's world', 'delve into'?\n"
        "3. VALUE: does it give one clear, concrete takeaway (not generic advice)?\n"
        "4. ENGAGEMENT: does the final non-hashtag line invite comments with a question or call-to-action?\n"
        "5. LENGTH: is it concise enough to be read fully on mobile?\n"
        "6. EMOJI USE: are there 5-7 expressive emojis placed where they add feeling? "
        "Too few feels flat; too many looks spammy.\n"
        "7. HASHTAGS: are 2-3 relevant hashtags woven into the body, with a final line of 3-5 hashtags?\n"
        "Score 1-10 overall. Be harsh - typical AI-generated posts should score 5-6.\n"
        "Return EXACTLY in this format, nothing else:\n"
        "SCORE: <number>\n"
        "FEEDBACK: <the single most impactful improvement, one sentence>\n\n"
        f"Post:\n{post_text}"
    )


def revise_prompt(post_text: str, feedback: str) -> str:
    return (
        f"Improve this LinkedIn post based on this critic feedback: '{feedback}'.\n"
        "Strict rules while improving:\n"
        "- Keep the same topic and core message.\n"
        "- First line MUST stay under 200 characters and work as a scroll-stopping hook.\n"
        "- No cliches like 'game-changer', 'in today's world', 'delve into'.\n"
        "- Use 5-7 well-placed emojis that add feeling or emphasis; never use two in a row.\n"
        "- Keep hashtags woven naturally inside the body.\n"
        "- Make the final non-hashtag line a short question or call-to-action, then keep the mandatory "
        "final hashtag line as the very last line.\n"
        "Return only the improved post text, nothing else.\n\n"
        f"Original post:\n{post_text}"
    )


def image_prompt_gen(post_text: str, topic: str = "", visual_direction: str = "") -> str:
    return (
        "You are a viral LinkedIn cartoon-infographic art director. Create an image like "
        "a hand-drawn LinkedIn explainer: comic panels, speech bubbles, sketch labels, "
        "bridge metaphors, arrows, and simple characters/objects that tell the idea.\n"
        f"POST TOPIC LABEL: {topic or 'unspecified'}\n\n"
        f"THIS RUN'S VISUAL DIRECTION: {visual_direction or 'choose the best fitting direction'}.\n"
        "Follow this direction unless it clearly conflicts with the post.\n\n"
        "Silently identify the post's structure: parallel work, sequence, comparison, "
        "hierarchy, overlap/intersection, or one standalone insight. Then choose ONE "
        "visual format: 6-panel comic story, 4-panel mistake-to-fix story, two-character "
        "dialogue, hand-drawn bridge explainer, before/after split sketch, whiteboard "
        "doodle map, ladder of levels, cause-effect chain, warning-to-solution scene, "
        "mini roadmap, or simple process flow. Inspiration only:\n"
        f"{CONCEPT_VISUAL_EXAMPLES}\n"
        "Return only a 90-130 word image prompt. Start with the concrete subject from "
        "the topic/post. Use text-free visuals by default. Only when a label is essential "
        "to explain the idea, include at most TWO exact readable text fragments in quotes, "
        "each 1-3 simple English words, as speech bubbles, callout labels, or sign text. "
        "Use no other text.\n\n"
        "Rules: clean hand-drawn cartoon infographic style, thick black outlines, white "
        "background, LinkedIn explainer look, topic-specific artifacts, expressive human "
        "or robot characters when useful, clear flow/story, generous spacing, large lettering, "
        "no photo-realistic stock image. "
        "For AI/model topics, show concrete model ecosystem artifacts: server racks, GPU "
        "trays, open workbenches, modular model blocks, researchers comparing systems, "
        "deployment paths. Avoid loose symbols like crowns, chess pieces, trophies, random "
        "monoliths, generic glowing brains, circuit wallpaper, and robot hands. Every quoted "
        "text fragment must be spelled exactly and legible; no gibberish, no extra letters, "
        "no repeated filler text, no watermark.\n\n"
        f"Post:\n{post_text[:500]}"
    )


def image_qa_prompt(post_context: str = "") -> str:
    relevance = ""
    if post_context.strip():
        relevance = (
            "RELEVANCE CHECK (caption-image match): this image was generated for a LinkedIn "
            "post with this context:\n"
            f"\"{post_context[:500]}\"\n"
            "Would a reader of that post instantly recognize the picture as being about the "
            "same idea? PASS when the scene clearly shows the post's central subject with "
            "concrete domain artifacts. Creative metaphors count only when anchored by the "
            "topic's real domain. FAIL when the image is generic stock filler, abstract "
            "wallpaper, or only a loose symbol like crowns, chess pieces, scales, trophies, "
            "random monoliths, or power objects with no visible connection to the topic.\n\n"
        )
    return (
        "You are a text-proofreader AND caption-relevance reviewer for an AI-generated image. "
        "Diffusion models often garble text AND drift off-topic, so verify both before "
        "passing it.\n\n"
        "Expected style: a hand-drawn LinkedIn explainer, comic, bridge sketch, comparison "
        "sketch, or simple process flow. Speech bubbles and short labels are allowed only "
        "when they are readable, correctly spelled, grammatical, and relevant. FAIL generic "
        "photo-realistic stock images, random decorative overlays, slide/dashboard UI, or "
        "abstract symbols with no concrete connection to the topic. A fully text-free image "
        "is OK when it is clearly related to the post's topic.\n\n"
    ) + relevance + (
        "STEP 1 - TRANSCRIBE: List every separate text fragment that is meant to "
        "be read - titles, labels, bullets, signs, anything inside speech bubbles. "
        "Ignore text that is too small, blurry, or in the far background to read "
        "confidently - do not count it as a fragment. Count only what you list.\n"
        "STEP 2 - CHECK each listed fragment against ALL rules:\n"
        "a. Spelling: every word must be a correctly-spelled English word "
        "(or a well-known proper noun/acronym like AWS, GPU). Reject any invented, "
        "misspelled, or half-real word (e.g. 'CLUTEP', 'PRODUCTIVIY').\n"
        "b. Legibility: no distorted, melted, overlapping, or doubled letters in "
        "fragments meant to be read clearly.\n"
        "c. Grammar: each fragment must be natural, grammatically valid English.\n"
        "d. Duplicates: the same label should not repeat as filler text.\n"
        "e. Gibberish: no random character strings or pseudo-text in any language.\n"
        "If a fragment you chose to list is genuinely unreadable even on a close "
        "look, mark it WRONG - do not guess.\n\n"
        "Answer in EXACTLY this format, nothing else:\n"
        "TEXTS: <all listed fragments, comma-separated, or 'none' if none qualify>\n"
        "VERDICT: <OK or BAD>\n"
        "ISSUES: <comma-separated list: the wrong text, layout problem, or 'UNRELATED: <the "
        "concrete scene this post actually needs instead>'; write 'none' if verdict is OK>"
    )
