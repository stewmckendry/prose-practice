"""Review English prose with Slopometer, explore writing rules and apply suggested edits.

- Pass plain text or Markdown, even one sentence. A path string is scored as prose.
- Use `check` for feedback. Look up a finding's rule with `rules` to see what triggered it.
- Use `apply` for a draft. Review tense, meaning and voice before accepting edits. “Impacted” can become “affect”.
- Scoring runs locally. First use may download spaCy's English model.
"""

from .core import *
from .core import __all__ as __all__
