import hashlib
import os

LINE = (
    "★★☆☆☆ Great location, terrible management: six years in his back "
    "pocket, a $14.99 meditation app he opens only to cancel, and $89 "
    "sneakers at 2:13 a.m. Sir, I am leather, not a financial plan."
)


def main():
    data = LINE.encode("utf-8")
    assert len(LINE) == 192
    assert len(data) == 202
    assert "\n" not in LINE
    digest = "7c441c3fb2ecf7a9bf5ae3a9b1905bb783225e17e2c55528fea29a49dc394f4a"
    assert hashlib.sha256(data).hexdigest() == digest
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
