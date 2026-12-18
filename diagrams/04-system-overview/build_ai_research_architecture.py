"""Build the existing single-page AI Research Architecture HTML, keeping its SVG kit.

Transition view: four Workspaces, shared Study Record, pinned Skills, sandbox and code
integrity rules. Execution follows logos-final.txt; current code gaps are in README.md.
The original Figure/page helpers preserve the palette, cards, fonts and 1280x720 frame.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_system_architecture_v3 as v3  # noqa: E402

Figure, page, LINK = v3.Figure, v3.page, v3.LINK
v3.ICONS.update({
    "Study Record": ("tb-database-import", v3.INK),
    "Skill Registry": ("tb-books", v3.INK),
    "Sandbox kernel": ("si-python", v3.INK),
    "Data": ("tb-robot", "#8C4FFF"),
    "Question &\nHypothesis": ("tb-robot", "#8C4FFF"),
    "Model Provider": ("si-openai", v3.INK),
})
OUT = Path(__file__).resolve().parent / "AI-Research-Architecture.html"


def ai_research():
    f = Figure()
    f.zone(24, 72, 192, 528, "Platform", "app")
    f.zone(280, 72, 720, 360, "BeyondAI-Scientist · Workspaces", "ai")
    f.zone(296, 220, 688, 196, "One agent per Workspace · OpenAI Agents SDK", "ai", dashed=True)
    f.zone(280, 480, 720, 120, "Code enforcement", "ext", dashed=True)
    f.zone(1032, 180, 208, 252, "Model and literature APIs", "ext", dashed=True)

    # Direct platform, record, Skill and sandbox relations; no automatic stage chain.
    f.arrow([(200, 308), (296, 308)])
    f.arrow([(296, 340), (200, 340)], dashed=True)
    f.arrow([(632, 220), (632, 184)])
    f.arrow([(200, 160), (248, 160), (248, 240), (296, 240)])
    f.arrow([(296, 364), (264, 364), (264, 496), (200, 496)])
    f.arrow([(680, 416), (680, 512)])
    f.arrow([(984, 280), (1040, 280)], color=LINK)
    f.arrow([(984, 380), (1040, 380)], color=LINK)

    f.node(40, 112, 160, 96, "Skill Registry", "Pinned versions")
    f.node(40, 288, 160, 64, "Platform API", "Runs and Links", "focal")
    f.node(40, 376, 160, 56, "Link decisions", "PM · receiver")
    f.node(40, 448, 160, 96, "Sandbox kernel", "Approved code")
    f.node(312, 120, 656, 64, "Study Record",
           "Objects · versions · hashes · approvals · exposure", "focal")

    workspaces = [
        ("Data", "Dataset · Finding", "Nine phases"),
        ("Question &\nHypothesis", "Question · Canvas", "Seven phases"),
        ("Experiment\nDesign", "Locked Protocol", "Nine steps · lock"),
        ("Execution", "Run · Package", "Five steps"),
    ]
    for i, (name, product, method) in enumerate(workspaces):
        f.node(312 + i * 168, 252, 152, 112, name, product)
        f.nodes[-1] += (
            f'<text x="{388 + i * 168}" y="358" fill="{v3.MUTED}" font-size="12" '
            f'font-family="{v3.MONO}" text-anchor="middle">{method}</text>'
        )
    f.node(312, 376, 656, 40, "Assistant · Methodologist · Skeptic · independent Critic")
    f.node(1040, 220, 192, 88, "Model Provider", "Agent model calls", "ext")
    f.node(1040, 336, 192, 88, "Literature APIs", "OpenAlex · arXiv", "ext")

    f.node(296, 512, 688, 80, "Integrity rules",
           "Provenance · no peeking · full ledger · claim limits")
    # A second sublabel stays inside the same original card treatment.
    f.nodes[-1] += (
        f'<text x="640" y="582" fill="{v3.MUTED}" font-size="12" '
        f'font-family="{v3.MONO}" text-anchor="middle">'
        'Independent checks · human decisions · reproducibility</text>'
    )

    f.label(248, 308, "Requests")
    f.label(248, 340, "Events")
    f.label(632, 202, "Records", "right")
    f.label(248, 190, "Loads Skills", "right")
    f.label(264, 456, "Runs code", "right")
    f.label(680, 460, "Enforces", "right")

    desc = (
        "BeyondAI-Scientist provides Data, Question and Hypothesis, Experiment Design and Execution "
        "Workspaces, each with an OpenAI Agents SDK agent calling the model provider. Their Study Record "
        "keeps versioned and hashed objects, approvals and exposure history. Skills are pinned "
        "per Workspace, approved code runs in the sandbox kernel, and seven integrity rules "
        "are enforced in code. Assistant, Methodologist, Skeptic and independent Critic roles "
        "support research; the Project Manager locks the Protocol. Execution expands experiments "
        "into recorded Runs, independently recomputes metrics and checks reproducibility, "
        "opening the sealed holdout only once after lock and labelling the Result exploratory "
        "or confirmatory. This Execution behaviour is the target direction."
    )
    return page("ai-research-v2", "Architecture · BeyondAI-Scientist · Figure IV-2",
                "AI research architecture",
                f.svg("ai-research-v2", "BeyondAI-Scientist AI research architecture", desc, []))


if __name__ == "__main__":
    OUT.write_text(ai_research())
    print("written", OUT)
