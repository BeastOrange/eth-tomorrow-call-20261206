"""Write the ETH tomorrow price call entry to the first writable output path."""

# The embedded forecast is a single-view call based on thin weekend liquidity and a liquidation cascade thesis, with a precise invalidation level.
from pathlib import Path
import sys

FORECAST = (
    "ETH closes tomorrow at $1,180. This -17% drop to $1,290 is not "
    "capitulation, it is the first liquidation leg: spot bids vanished, "
    "leveraged longs are still defending, funding has not reset, and every "
    "bounce gets sold into thin weekend liquidity. The $1,243 low is a "
    "magnet, not support - stops and liquidation triggers sit below it, and "
    "breaking it forces the next cascade to $1,150-$1,180, where real spot "
    "demand last appeared. No Sunday catalyst reverses these flows. "
    "Invalidation: a 4-hour close above $1,365 reclaims the breakdown and "
    "kills this thesis."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def main() -> int:
    """Write FORECAST to the first available output path."""
    for target in OUTPUT_PATHS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(FORECAST, encoding="utf-8")
            print(f"Wrote {len(FORECAST)} bytes to {target}")
            return 0
        except OSError as exc:
            print(f"Failed to write {target}: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
