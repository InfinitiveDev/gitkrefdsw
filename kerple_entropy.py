import json, random, base64
from datetime import datetime

def encode_kerple_entropy(data: str, seed=42) -> bytes:
    payload = data.encode("utf-8")
    shuffled = list(payload)
    random.Random(seed).shuffle(shuffled)

    with_decoys = []
    for i, b in enumerate(shuffled):
        with_decoys.append(b)
        if i % 5 == 0:
            with_decoys.append(random.choice([0xFF, 0x00, 0xAA]))

    metadata = {
        "version": "entropy-1.0",
        "timestamp": datetime.utcnow().isoformat(),
        "seed": seed,
        "length": len(payload)
    }
    meta_block = json.dumps(metadata).encode("utf-8")
    meta_length = len(meta_block).to_bytes(4, "big")

    return b"KERPLE01" + meta_length + meta_block + bytes(with_decoys)

def decode_kerple_entropy(file_path: str) -> dict:
    with open(file_path, "rb") as f:
        raw = f.read()

    assert raw[:8] == b"KERPLE01"
    meta_length = int.from_bytes(raw[8:12], "big")
    meta_block = raw[12:12+meta_length]
    metadata = json.loads(meta_block.decode("utf-8"))

    scrambled = raw[12+meta_length:]
    seed = metadata["seed"]
    length = metadata["length"]

    # Remove decoys by slicing only the expected payload length
    purified = []
    for i in range(len(scrambled)):
        if len(purified) >= length:
            break
        if scrambled[i] in [0xFF, 0x00, 0xAA]:
            continue
        purified.append(scrambled[i])

    indices = list(range(length))
    shuffled_indices = indices.copy()
    random.Random(seed).shuffle(shuffled_indices)

    restored = [0] * length
    for i, idx in enumerate(shuffled_indices):
        restored[idx] = purified[i]

    return {
        "metadata": metadata,
        "content": bytes(restored).decode("utf-8")
    }
