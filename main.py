"""A 2 A.M. text from the account, itemising the damage."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Statement:
    balance: str = "$9.16"
    purchase: str = "the $68 emergency sword"
    verdict: str = "it is decorative, the shipping was not, and neither was your judgment"

    def text(self) -> str:
        line = (
            f"Hi, it's your balance: {self.balance}. "
            f"That {self.purchase} just landed — {self.verdict}."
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
    print(len(line), "chars, statement sent")


if __name__ == "__main__":
    main()
