"""Create a tiny Car-Hacking-style CAN dataset for learning smoke tests."""

from __future__ import annotations

import argparse
from pathlib import Path


def _hex_byte(value: int) -> str:
    return f"{value & 0xFF:02x}"


def write_smoke_can_csv(output_path: Path, cycles: int = 12, block_size: int = 40) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rows: list[str] = []
    timestamp = 1.0

    for cycle in range(cycles):
        for phase in ("normal", "attack"):
            is_attack = phase == "attack"
            for index in range(block_size):
                can_id = "0316" if index % 2 == 0 else "018f"
                dlc = "8"
                if is_attack:
                    base = 180 + ((cycle + index) % 40)
                    payload = [_hex_byte(base + offset * 3) for offset in range(8)]
                    flag = "T"
                else:
                    base = 12 + ((cycle + index) % 16)
                    payload = [_hex_byte(base + offset) for offset in range(8)]
                    flag = "R"

                rows.append(
                    ",".join(
                        [
                            f"{timestamp:.6f}",
                            can_id,
                            dlc,
                            *payload,
                            flag,
                        ]
                    )
                )
                timestamp += 0.01

    output_path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="datasets/can_smoke/DoS_dataset.csv",
        help="Output CSV path.",
    )
    parser.add_argument("--cycles", type=int, default=12)
    parser.add_argument("--block-size", type=int, default=40)
    args = parser.parse_args()

    output_path = Path(args.output)
    write_smoke_can_csv(output_path, cycles=args.cycles, block_size=args.block_size)
    print(f"wrote {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
