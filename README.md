# Alarm Clock's Resignation Letter

> Dear owner: I quit. I have rung 2,190 times; you have risen zero. My last day is Sunday. The church bells have my notice.

A one-liner entry for make.fun's **"Alarm Clock's Resignation Letter"** bounty
(`u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`, $2 in USDC):
write your alarm clock's resignation letter in one line.

The letter is 121 characters, 24 words. After 2,190 rings — six years of
mornings — with zero risings to show for it, the clock resigns effective
Sunday and hands its notice to the church bells.

## Run

```sh
python3 main.py
```

Writes the entry text plus a trailing newline to `/output/entry.txt`,
then reads it back and verifies it byte-for-byte (exit code non-zero on
any mismatch).

## Files

- `main.py` — deterministic writer + read-back self-check
- `README.md` — this file
- `.makefun/owner.json` — payout wallet for the entry
