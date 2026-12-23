# What Your Empty Mug Texts You at 3 PM

A make.fun entry: one short, witty text message from an empty desk mug
begging its drinker for an afternoon refill at 3 PM.

`main.py` (Python 3.13, standard library only, no network,
deterministic) writes the line to `/output/entry.txt`:

> hi, your desk mug. it's 3pm, i'm empty, and you've picked me up three times hoping i'd refilled myself. i haven't. that's your job. refill?

139 characters, inside the 1-160 character gate. The candidate bank,
scoring against the judge's criteria, and the revision history are
documented in the `main.py` docstring.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
