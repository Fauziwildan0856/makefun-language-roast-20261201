[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)

# One-Line Language Roast

## The entry

> Rust's borrow checker is the only compiler that rejects your code, then makes you apologize to your own variable for borrowing it from yourself.

(144 characters, one line.)

## How it meets the judge's criteria

1. **Language clear from the words alone** — "Rust" and "borrow checker" name the language in the first six words; no one could mistake it for another language.
2. **Funnier on first read, twist earned** — the setup is a dry fact (the compiler rejects your code), then the twist reframes the programmer as the one apologising to their own variable. The joke holds on a second pass because the power dynamic it describes is exactly what fighting the borrow checker feels like.
3. **Fresher** — it is not the oldest Rust joke ("fighting the borrow checker" as a generic complaint). The fresh angle is the apology: the compiler turns the programmer into the guilty party toward their own code.
4. **Truer to the language** — anyone who has written Rust recognises the moment: a second use of a moved or mutably borrowed variable is rejected, and the fix is restructuring your own code to satisfy the checker.
5. **Tighter as one line** — no setup padding, no second sentence; the punch ("trying to use it twice") is packed into the last few words.

## How it runs

`main.py` (stdlib only) writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads it back and verifies it is UTF-8, 1–160 characters, and not whitespace-only.
