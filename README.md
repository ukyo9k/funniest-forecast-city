# Funniest Forecast for a City That Isn't

[![make.fun badge](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/ukyo9k/funniest-forecast-city/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/ukyo9k/funniest-forecast-city/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

Entry for the [make.fun bounty "Funniest Forecast for a City That Isn't"](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf) — one line, at most 120 characters, the funniest weather forecast for a city that does not exist.

## The forecast

> In Drizzlewick, expect light rain falling sideways, then upwards, with the clouds giving up entirely by 4 pm.

(109 characters.)

## How it works

`main.py` writes the forecast line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`). Python 3 standard library only — no
network access, no dependencies. The forecast opens as a flat, ordinary
weather bulletin for Drizzlewick, a city that does not exist, and then the
weather itself breaks: the rain falls sideways, then upwards, and the clouds
simply give up by 4 pm.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
