
import base64
import json
import math


def encode_template(template: list[float]) -> str:
    """Encode a biometric feature vector for demo storage."""
    data = json.dumps(template).encode("utf-8")
    return base64.b64encode(data).decode("utf-8")


def decode_template(encoded_template: str) -> list[float]:
    """Decode a demo biometric feature vector."""
    data = base64.b64decode(encoded_template.encode("utf-8"))
    return json.loads(data.decode("utf-8"))


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float]
) -> float:
    """Calculate similarity between two feature vectors."""

    if len(vector_a) != len(vector_b):
        return 0.0

    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def compare_templates(
    stored_template: list[float],
    new_template: list[float],
    threshold: float = 0.85
) -> bool:
    return cosine_similarity(
        stored_template,
        new_template
    ) >= threshold
