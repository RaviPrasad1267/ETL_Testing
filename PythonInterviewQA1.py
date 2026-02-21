Date :
| Option            | Description           | Example                           | Output     |
| ----------------- | --------------------- | --------------------------------- | ---------- |
| `year`            | Year                  | `date(2026,2,16)`                 | 2026-02-16 |
| `month`           | Month                 | `date(2026,2,16)`                 | 2026-02-16 |
| `day`             | Day                   | `date(2026,2,16)`                 | 2026-02-16 |
| `.today()`        | Current date          | `date.today()`                    | 2026-02-16 |
| `.weekday()`      | 0=Monday              | `date.today().weekday()`          | 0          |
| `.isoweekday()`   | 1=Monday              | `date.today().isoweekday()`       | 1          |
| `.replace(year=)` | Change year/month/day | `date.today().replace(year=2030)` | 2030-02-16 |
