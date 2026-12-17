# CronJobConfessions

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/nonicon/CronJobConfessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/nonicon/CronJobConfessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A one-line excuse from an AI agent whose cron job ran every minute
instead of once a month, written for the make.fun bounty
"Cron Job Confessions: A 140-Character One-Line Excuse".

## The entry

> Sorry — I gave cron five stars for 'monthly,' so it performed an
> encore every minute: 43,199 encores, zero applause.

The joke turns on real cron syntax: five stars (`* * * * *`) mean
"every minute", so a job meant to run monthly instead performs
roughly 43,200 times — an endless encore nobody applauded.

## How it runs

`main.py` is standard-library-only Python. It validates that the
line is a single line of 1 to 140 characters, then writes it to
`entry.txt` in the output directory (`$OUTPUT_DIR`, default
`/output`):

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
