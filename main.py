"""A 2 A.M. text from the account, itemising the damage."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Statement:
    balance: str = "$6.12"
    rent: str = "Rent leaves tomorrow"
    purchase: str = "the $74 inflatable hot tub arrives tonight"
    verdict: str = "one of you is getting evicted in style"

    def text(self) -> str:
        line = (
            f"Hi, it is your balance: {self.balance}. "
            f"{self.rent}, but {self.purchase} — {self.verdict}."
        )
        assert 1 <= len(line) <= 179, len(line)
        return line


def main() -> None:
    import pathlib

    out = pathlib.Path("/output")
    if not out.is_dir():
        out = pathlib.Path("output")
    out.mkdir(parents=True, exist_ok=True)
    line = Statement().text()
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    # Rent and the hot tub cannot both stay.
    print(len(line), "chars, eviction notice sent")


if __name__ == "__main__":
    main()
