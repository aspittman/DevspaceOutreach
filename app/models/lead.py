from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Lead:
    name: str
    website: str
    email: Optional[str] = None

    issues: Dict[str, List[str]] = field(default_factory=lambda: {
        "speed": [],
        "seo": [],
        "technical": [],
        "bugs": [],
        "ux": [],
    })

    score: int = 0
    main_issue: Optional[str] = None
    pitch_angle: Optional[str] = None