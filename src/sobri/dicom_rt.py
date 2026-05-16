"""Research-safe DICOM-RT placeholders.

The core SOBRI package intentionally avoids heavy DICOM dependencies.
Install optional extras in future versions with ``sobri-rt[dicom]`` when
DICOM parsing workflows become available.
"""

from __future__ import annotations


def load_rt_dose(*args: object, **kwargs: object) -> None:
    """Placeholder for future RT Dose loading."""
    raise NotImplementedError(
        "DICOM-RT dose loading is not implemented in SOBRI v0.1.0. "
        "SOBRI is intended for research workflow automation only and must not "
        "be used for treatment planning or patient care."
    )


def load_rt_structure_set(*args: object, **kwargs: object) -> None:
    """Placeholder for future RT Structure Set loading."""
    raise NotImplementedError(
        "DICOM-RT structure loading is not implemented in SOBRI v0.1.0. "
        "SOBRI is not a medical device, diagnostic system, or treatment "
        "planning system."
    )
